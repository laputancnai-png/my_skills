# My Codex Skills

This repository contains personal Codex skills for visual explanation and video production workflows.

## Skills

### `ai-infographic-generator`

Creates a single-panel infographic from source text or a concept brief.

Use it for:

- visual summaries of articles, reports, chapters, or ideas
- metaphor-led explainer graphics
- hand-drawn dashboard-style infographics
- Chinese or English infographic prompts where the output should be a single raster image

Default visual style:

- 16:9 infographic composition
- vintage American comic / hand-drawn illustration style
- cream or lightly textured paper background
- large readable labels, short bullets, arrows, and visual metaphors
- bottom-right image watermark: `©Laputan Yao`

### `article-to-infographic-video`

Turns an article, PDF chapter, essay, or long-form source into a Chinese narrated infographic video.

The workflow:

1. Extracts the requested source section.
2. Writes a Chinese summary and narration script.
3. Splits the script into timed narration segments.
4. Builds an 8-beat storyboard by default.
5. Uses `ai-infographic-generator` to generate one image per visual beat.
6. Assembles the images and Mandarin narration into an MP4 with aligned image timing.
7. Writes WeChat short-video copy.

Default output structure:

- `source_excerpt.md`
- `summary_zh.md`
- `script_zh.md`
- `storyboard.md`
- `image_prompts.md`
- `images/01.png`, `images/02.png`, ...
- `build/narration.mp3`
- `build/subtitles.srt`
- `output/final.mp4`
- `output/wechat_copy.md`

Notes:

- Chinese subtitles are generated as an artifact but are not burned into the video by default.
- Image timing is aligned through `build/image_groups.json`.
- Video assembly does not add a separate video-level watermark by default, because generated infographic images already include `©Laputan Yao`.

## Layout

```text
.
├── ai-infographic-generator/
│   └── SKILL.md
└── article-to-infographic-video/
    ├── SKILL.md
    └── scripts/
        └── assemble_video.py
```
