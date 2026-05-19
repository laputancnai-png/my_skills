import argparse
import asyncio
import json
import shutil
import subprocess
import textwrap
from pathlib import Path

import edge_tts
from PIL import Image, ImageFilter


W, H = 1920, 1080
FPS = 24
VOICE = "zh-CN-YunyangNeural"
RATE = "+5%"


def run(cmd):
    subprocess.run(cmd, check=True)


def media_duration(path):
    result = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
    )
    return float(result.stdout.strip())


def srt_time(seconds):
    millis = int(round((seconds - int(seconds)) * 1000))
    whole = int(seconds)
    h = whole // 3600
    m = (whole % 3600) // 60
    s = whole % 60
    return f"{h:02}:{m:02}:{s:02},{millis:03}"


def load_segments(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return [(item["text"], float(item["duration"])) for item in data]


def numbered_images(image_dir):
    paths = sorted(Path(image_dir).glob("*.png"))
    if not paths:
        raise FileNotFoundError(f"No PNG images found in {image_dir}")
    return paths


def normalize_images(image_dir, out_dir):
    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    for idx, src in enumerate(numbered_images(image_dir), 1):
        image = Image.open(src).convert("RGB")

        cover_scale = max(W / image.width, H / image.height)
        cover_size = (round(image.width * cover_scale), round(image.height * cover_scale))
        background = image.resize(cover_size, Image.Resampling.LANCZOS)
        left = (background.width - W) // 2
        top = (background.height - H) // 2
        background = background.crop((left, top, left + W, top + H))
        background = background.filter(ImageFilter.GaussianBlur(28))
        background = background.point(lambda p: int(p * 0.72 + 245 * 0.28))

        fit_scale = min(W / image.width, H / image.height)
        fit_size = (round(image.width * fit_scale), round(image.height * fit_scale))
        foreground = image.resize(fit_size, Image.Resampling.LANCZOS)
        x = (W - foreground.width) // 2
        y = (H - foreground.height) // 2
        background.paste(foreground, (x, y))
        background.save(out_dir / f"{idx:02d}.png", optimize=True)


def write_concat(image_dir, durations, concat_path):
    images = numbered_images(image_dir)
    if len(images) != len(durations):
        raise ValueError(f"Image count {len(images)} does not match duration count {len(durations)}")

    lines = []
    for image, duration in zip(images, durations):
        lines.append(f"file '{image}'")
        lines.append(f"duration {duration}")
    lines.append(f"file '{images[-1]}'")
    concat_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def scaled_durations(durations, target_total):
    total = sum(durations)
    if not target_total or total <= 0:
        return durations
    scale = target_total / total
    return [duration * scale for duration in durations]


def image_durations(args, segments, image_count, target_total=None):
    if args.image_groups_json:
        groups = json.loads(Path(args.image_groups_json).read_text(encoding="utf-8"))
        durations = []
        for group in groups:
            durations.append(sum(segments[int(index) - 1][1] for index in group))
    elif args.image_durations_json:
        durations = json.loads(Path(args.image_durations_json).read_text(encoding="utf-8"))
        durations = [float(item) for item in durations]
    elif len(segments) == image_count:
        durations = [duration for _, duration in segments]
    else:
        total = sum(duration for _, duration in segments)
        durations = [total / image_count] * image_count

    if len(durations) != image_count:
        raise ValueError(f"Image duration count {len(durations)} does not match image count {image_count}")
    return scaled_durations(durations, target_total)


def write_subtitles(segments, srt_path, target_total=None):
    durations = scaled_durations([duration for _, duration in segments], target_total)
    current = 0
    blocks = []
    block_idx = 1
    for (text, _), duration in zip(segments, durations):
        chunks = textwrap.wrap(text, width=26)
        pairs = ["\n".join(chunks[i : i + 2]) for i in range(0, len(chunks), 2)]
        slice_duration = duration / max(1, len(pairs))
        for pair in pairs:
            end = current + slice_duration
            blocks.append(f"{block_idx}\n{srt_time(current)} --> {srt_time(end)}\n{pair}\n")
            current = end
            block_idx += 1
    srt_path.write_text("\n".join(blocks), encoding="utf-8")


async def write_audio(segments, audio_path):
    text = "\n".join(text for text, _ in segments)
    communicate = edge_tts.Communicate(text, VOICE, rate=RATE)
    await communicate.save(str(audio_path))


def assemble(concat_path, srt_path, audio_path, output_path, video_no_audio, burn_subtitles=True):
    run(
        [
            "ffmpeg",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(concat_path),
            "-vf",
            f"fps={FPS},format=yuv420p",
            "-c:v",
            "libx264",
            "-r",
            str(FPS),
            str(video_no_audio),
        ]
    )

    filters = []
    if burn_subtitles:
        filters.append(
            f"subtitles={srt_path}:force_style='"
            "FontName=Noto Sans CJK SC,FontSize=14,PrimaryColour=&H00FFFFFF,"
            "OutlineColour=&H90000000,BorderStyle=1,Outline=1,Shadow=0,MarginV=34'"
        )
    if assemble.watermark_title or assemble.watermark_subtitle:
        font = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        title = (assemble.watermark_title or "").replace("'", r"\'")
        subtitle = (assemble.watermark_subtitle or "").replace("'", r"\'")
        filters.append(
            "drawbox=x=iw-450:y=ih-102:w=410:h=78:color=black@0.42:t=fill"
        )
        if title:
            filters.append(
                f"drawtext=fontfile={font}:text='{title}':x=w-428:y=h-90:fontsize=22:"
                "fontcolor=white@0.92:shadowcolor=black@0.70:shadowx=1:shadowy=1"
            )
        if subtitle:
            filters.append(
                f"drawtext=fontfile={font}:text='{subtitle}':x=w-428:y=h-58:fontsize=19:"
                "fontcolor=white@0.86:shadowcolor=black@0.70:shadowx=1:shadowy=1"
            )
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(video_no_audio),
        "-i",
        str(audio_path),
    ]
    if filters:
        cmd.extend(["-vf", ",".join(filters)])
    cmd.extend(
        [
            "-c:v",
            "libx264",
            "-c:a",
            "aac",
            "-b:a",
            "160k",
            "-shortest",
            str(output_path),
        ]
    )
    run(cmd)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--image-dir", required=True)
    parser.add_argument("--segments-json", required=True)
    parser.add_argument("--image-durations-json")
    parser.add_argument("--image-groups-json")
    parser.add_argument("--output", required=True)
    parser.add_argument("--workdir", required=True)
    parser.add_argument("--audio")
    parser.add_argument("--watermark-title")
    parser.add_argument("--watermark-subtitle")
    parser.add_argument("--no-subtitles", action="store_true")
    args = parser.parse_args()

    workdir = Path(args.workdir)
    workdir.mkdir(parents=True, exist_ok=True)
    normalized = workdir / "normalized"
    concat_path = workdir / "images.txt"
    srt_path = workdir / "subtitles.srt"
    audio_path = Path(args.audio) if args.audio else workdir / "narration.mp3"
    video_no_audio = workdir / "video_no_audio.mp4"
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    segments = load_segments(args.segments_json)
    normalize_images(Path(args.image_dir), normalized)
    images = numbered_images(normalized)
    if not audio_path.exists():
        asyncio.run(write_audio(segments, audio_path))
    audio_duration = media_duration(audio_path)
    write_concat(normalized, image_durations(args, segments, len(images), audio_duration), concat_path)
    write_subtitles(segments, srt_path, audio_duration)
    assemble.watermark_title = args.watermark_title
    assemble.watermark_subtitle = args.watermark_subtitle
    assemble(concat_path, srt_path, audio_path, output_path, video_no_audio, burn_subtitles=not args.no_subtitles)
    print(output_path)


if __name__ == "__main__":
    main()
