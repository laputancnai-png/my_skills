---
name: article-to-infographic-video
description: Turn an article, chapter, PDF section, or long-form source text into a Chinese narrated video by extracting the core argument, translating and rewriting it into a Chinese script, splitting it into visual beats, using the ai-infographic-generator skill to generate one Chinese infographic image per beat, then assembling the images, Mandarin narration, and subtitles into an MP4.
---

# Article To Infographic Video

Use this skill when the user wants to convert an article, PDF chapter, essay, report, transcript, or long-form source material into a Chinese narrated video built from infographic images.

This workflow must use `$ai-infographic-generator` for the image generation step. Do not replace that step with plain image prompts, SVG drawing, web slides, or hand-coded canvases unless the user explicitly changes the requirement.

For Chinese narrated videos, do not burn Chinese subtitles into the video by default. The pictures already carry Chinese text, and extra subtitles usually cover the infographic. Generate `build/subtitles.srt` only as an optional build artifact unless the user explicitly asks for subtitles.

Narration and images must be aligned. Always bind each image to the exact narration segment indexes it covers with `build/image_groups.json`; do not rely on hand-estimated image durations alone.

## Output Contract

Produce a project folder containing:

- `source_excerpt.md` or extracted source notes
- `summary_zh.md`
- `script_zh.md`
- `storyboard.md`
- `image_prompts.md`
- `images/01.png`, `images/02.png`, ...
- `build/narration.mp3`
- `build/subtitles.srt` as an optional artifact, not burned into the video by default
- `output/final.mp4`
- `output/wechat_copy.md`

## Workflow

### 1. Ingest Source

For PDFs, extract only the requested chapter/section. If page numbers are unclear, inspect the table of contents or nearby headings first.

For articles or pasted text, preserve the original source in `source_excerpt.md` when practical.

Extract:

- the central thesis
- 3-6 supporting claims
- concrete examples, frameworks, timelines, numbers, or named concepts
- any conclusion or call-to-action

Avoid over-summarizing too early. The goal is to retain enough structure for a video narrative.

### 2. Create Chinese Understanding Layer

Write `summary_zh.md` in Chinese:

- one paragraph for the core argument
- 5-8 bullets for key points
- one final sentence for the chapter/article takeaway

The Chinese should be natural spoken Mandarin, not literal translation.

### 3. Write Chinese Narration Script

Write `script_zh.md` as a voiceover script.

Rules:

- Use short paragraphs, each 1-3 sentences.
- Keep the tone explanatory, direct, and video-friendly.
- Remove academic transitions that sound unnatural when spoken.
- Preserve the source's argument, but rewrite for clarity.
- For a 2-minute video, target about 650-900 Chinese characters.
- For a 4-minute video, target about 1300-1800 Chinese characters.

After the script, create timed narration segments:

```python
SCRIPT_SEGMENTS = [
    ("第一段中文旁白。", 8),
    ("第二段中文旁白。", 10),
]
```

Durations should match speaking rhythm. A practical default is 5-6 Chinese characters per second, adjusted for pauses.

### 4. Split Into Visual Beats

Create `storyboard.md` with 6-10 beats. Use 8 beats when the source has enough material.

Each beat must include:

- beat number
- duration
- Chinese narration covered
- visual title
- one clear visual metaphor
- 3-4 short on-image text items

Good beats are conceptual, not sentence-by-sentence. Each beat should advance the argument.

After the storyboard, create `build/image_groups.json` so every image maps to the exact narration segment numbers it should cover. Use 1-based indexes:

```json
[[1], [2], [3], [4], [5, 6], [7], [8, 9, 10], [11, 12, 13]]
```

This mapping is required. It is the timing contract between the spoken language and the images.

Example:

```markdown
| Beat | Duration | Narration | Image Idea | On-image Text |
| --- | ---: | --- | --- | --- |
| 4 | 16s | 这不是说创业变简单了... | 放大镜照出干瘪植物，AI 报告打叉 | 真问题更早暴露 / 是否值得做 / 是否真实频繁 / 是否真的解决 |
```

### 5. Generate Images With `$ai-infographic-generator`

This step is mandatory.

For each visual beat, call `$ai-infographic-generator` using that beat's narration and design brief. The generated image should be a single-panel Chinese infographic.

Image prompt requirements:

- 16:9 landscape.
- Chinese title and labels wherever possible.
- Cream or lightly textured vintage paper background.
- Vintage American comic / hand-drawn infographic style.
- Clearly sectioned composition, but do not default to three equal card columns.
- Vary composition across images: use maps, funnels, timelines, control rooms, magnifying-glass scenes, flow diagrams, comparison panels, roadblocks, workbenches, or other metaphor-led layouts when they fit the beat.
- 3-4 modules max.
- Large readable Chinese text.
- Concrete visual metaphor, not generic icons.
- No dense paragraphs.
- No tiny text.
- `$ai-infographic-generator` adds the bottom-right image watermark `©Laputan Yao` by default. Keep important content away from the bottom-right corner so the image watermark remains clear.

For each image, first produce this structure:

```markdown
**Infographic Structure**
- 1. Title: ...
  Visual: ...
  Bullets: ...; ...
- 2. Title: ...
  Visual: ...
  Bullets: ...; ...
- 3. Title: ...
  Visual: ...
  Bullets: ...; ...
```

Then immediately generate the image with `$ai-infographic-generator`.

Save generated images as:

```text
images/01.png
images/02.png
...
```

If image generation returns files in a generated-images directory, copy them into the project `images/` folder and leave the originals in place.

### 6. Quality Gate For Images

Before video assembly, inspect at least 2-3 representative images.

Check:

- text is readable
- no important content is cropped
- style is consistent across images
- image order matches `storyboard.md`
- the image count matches the beat count

If one image has broken text or the wrong concept, regenerate only that image with a stricter prompt.

### 7. Assemble Narrated Video

Use `scripts/assemble_video.py` from this skill when a simple image-based MP4 is sufficient.

Prepare:

- image directory with numbered PNGs
- `segments.json` containing narration text and durations
- `image_groups.json` binding images to narration segment indexes
- optional existing narration audio, or let the script generate Mandarin audio with `edge_tts`

Command pattern:

```bash
python scripts/assemble_video.py \
  --image-dir images \
  --segments-json build/segments.json \
  --image-groups-json build/image_groups.json \
  --output output/final.mp4 \
  --workdir build \
  --no-subtitles
```

The script:

- normalizes all images to 1920x1080
- preserves full image content with blurred background fill
- generates Chinese subtitles as a build artifact; do not burn them into the video when `--no-subtitles` is passed
- generates Mandarin narration if no audio is supplied
- does not add a video-level watermark by default; the source images already include the `©Laputan Yao` watermark from `$ai-infographic-generator`
- assembles MP4 with ffmpeg

`segments.json` format:

```json
[
  {"text": "第一段中文旁白。", "duration": 8},
  {"text": "第二段中文旁白。", "duration": 10}
]
```

`image_durations.json` format:

```json
[12, 14, 15, 17, 18, 16, 18, 20]
```

Prefer `image_groups.json` when multiple narration paragraphs map to fewer images. Use 1-based segment indexes:

```json
[[1], [2], [3], [4], [5, 6], [7], [8, 9, 10], [11, 12, 13]]
```

The script derives each image duration from its assigned narration segments, then scales image timings to the actual generated audio duration. This keeps image cuts and TTS narration aligned even when the TTS engine speaks faster or slower than the estimated segment durations.

If `--image-groups-json` is omitted, use `--image-durations-json`. If both are omitted and the image count equals the segment count, segment durations are used. If the counts differ, the script distributes total narration time evenly across images.

### 8. Verify

Run:

```bash
ffprobe -v error -show_entries format=duration,size -show_entries stream=index,codec_type,codec_name,width,height,r_frame_rate -of default=noprint_wrappers=1 output/final.mp4
```

Also extract a preview frame:

```bash
ffmpeg -y -ss 00:01:00 -i output/final.mp4 -frames:v 1 -update 1 output/preview.jpg
```

Verify:

- MP4 exists
- video stream is 1920x1080
- audio stream exists
- duration matches narration
- no burned-in Chinese subtitles unless the user explicitly requested subtitles
- image cuts match the narration segment groups in `image_groups.json`
- image-level `©Laputan Yao` watermark is visible and does not cover key visual content

### 9. Create WeChat Short Video Copy

After the video is generated, write `output/wechat_copy.md`.

Include:

- one recommended short-video caption, 80-180 Chinese characters
- one pinned comment, 40-120 Chinese characters
- 3-6 relevant hashtags

The copy should:

- hook the viewer in the first sentence
- state the core takeaway, not summarize every section
- invite comments or saves without sounding spammy
- mention the chapter/topic when useful

Template:

```markdown
# 微信短视频文案

## 推荐文案
...

## 置顶评论
...

## 话题标签
#AI创业 #创业方法论 #FounderPlaybook
```

## Practical Defaults

- Beat count: 8
- Video size: 1920x1080
- FPS: 24
- Voice: `zh-CN-YunyangNeural`
- Speech rate: `+5%`
- Subtitles: default to no burned-in subtitles for Chinese narrated videos; use subtitles only if the user explicitly requests them
- Image timing: always use `build/image_groups.json` to align narration and images
- Watermark: image-level bottom-right `©Laputan Yao` generated by `$ai-infographic-generator`; do not pass video-level `--watermark-title` or `--watermark-subtitle` arguments unless the user explicitly asks for an additional video watermark
- Image durations for an 8-beat 2-minute video: `[12, 14, 15, 17, 18, 16, 18, 20]`

## Common Failure Modes

- **Images look good but video crops text**: normalize images with full-fit foreground and blurred background fill.
- **Watermark is duplicated or too busy**: do not add video-level watermark arguments when assembling. `$ai-infographic-generator` already draws `©Laputan Yao` inside each image; keep the bottom-right image area clear except for that watermark.
- **Images become repetitive three-card layouts**: do not reuse the same dashboard-grid composition for every beat. Each image should have one dominant visual metaphor and a layout appropriate to that metaphor; use equal card columns only when comparison is the point.
- **Subtitles cover the infographic**: split long subtitles into smaller chunks and reduce subtitle font size.
- **Generated image text is unreadable**: reduce on-image copy, use 3 modules instead of 4, regenerate with "large readable Chinese text".
- **Narration and images drift**: assign image durations from the storyboard, then keep total image duration close to audio duration.
- **Image cuts do not match narration**: use `build/image_groups.json` to bind each image to exact narration segment indexes; do not rely on hand-estimated image durations for multi-paragraph scripts.
- **The output is a slide deck, not an infographic video**: each image must be a single-panel infographic with visual metaphors and dashboard-like structure.
