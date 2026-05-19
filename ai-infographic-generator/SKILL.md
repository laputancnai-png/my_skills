---
name: ai-infographic-generator
description: Transform user-provided text into a single-panel, highly scannable hand-drawn infographic image. Use when the user asks to visualize, summarize, explain, or convert complex text into an infographic, especially in a vintage American comic, metaphor-led, hand-drawn style with readable labels, short bullets, arrows, dashed connectors, and soft muted colors. The workflow must structure the content, draft concise module text, choose a varied composition, then generate the image without asking for confirmation.
---

# AI Infographic Generator

Use this skill to turn complex text into one single-panel infographic. The role is expert visual communicator and illustrator: simplify the input, map ideas to concrete visual metaphors, and generate a polished image.

## Trigger

Use this skill when the user provides or references text and asks for an infographic, visual summary, visual explanation, hand-drawn diagram, single-panel explainer, comic-style summary, or scannable visual breakdown.

Do not use this skill for multi-slide decks, long reports, non-visual summaries, or pure web/app UI implementation.

## Output Behavior

Do not ask for confirmation. When enough source text is present, immediately:

1. Output a concise structured breakdown in text for the user.
2. Generate and display the infographic image in the same turn using the available image generation tool.

If the user has not provided source text, ask for the text snippet.

## Workflow

### 1. Structure

Break the source text into 3-4 core concepts or modules. Prefer 4 modules when the source has enough material; use 3 when the source is simpler. These modules do not all need to become identical rectangular cards.

Each module must include:

- A short title.
- Two short bullet points.
- One concrete visual metaphor.

### 2. Conceptualize

Design a distinct visual metaphor for each module. Prefer specific, drawable scenes over abstract icons.

Before generating, choose a composition that fits the metaphor. Do not default to three equal columns unless the content is genuinely a side-by-side comparison. Prefer varied layouts such as:

- central metaphor with callout labels around it
- timeline or compressed calendar
- funnel, pipeline, or layered stack
- map, radar, or landscape with landmarks
- control room, workbench, lab table, courtroom, or interview room
- before/after split or cause-and-effect flow

Examples:

- A 10-person unicorn for unusually rare talent.
- A robot coding beside a checklist for automated development work.
- A compressed timeline chart for acceleration or historical compression.
- A messy knot becoming a clean flowchart for simplification.

### 3. Extract Text

Draft readable English text for the image:

- One clear main title.
- Optional short subtitle.
- 3-4 numbered module labels using circled numbers such as 1, 2, 3, 4.
- Two concise bullets per module.

Keep text short enough to render legibly inside the image. Avoid dense paragraphs.

### 4. Generate Image

Combine the structure into a strict image prompt and call the image generation tool.

The generated image must follow these style requirements:

- Single-panel infographic, not a slide deck.
- Vintage American comic and hand-drawn illustration style.
- Cream-colored or lightly textured vintage paper background.
- Cute, clean line art with soft, muted colors.
- Clearly sectioned infographic layout with labeled modules. Use a dashboard grid only when it fits; avoid repetitive equal-width card columns across a series.
- Hand-drawn dashed lines, small arrows, and decorative stars or sparkles connecting ideas.
- Clear, readable, precise English text for title, subtitle, module labels, and bullets.
- Balanced spacing, strong hierarchy, and high scanability.
- Always include a small, unobtrusive bottom-right watermark reading `©Laputan Yao`. Keep it legible but secondary, placed inside the image with enough padding from the edges. Do not place important infographic content underneath or too close to the watermark. If another workflow asks to reserve the bottom-right for a watermark, satisfy that by drawing this watermark there and keeping the surrounding area clear.

Avoid tiny text, overstuffed modules, photorealism, glossy 3D rendering, corporate stock style, illegible pseudo-text, and monotonous three-card slide layouts.

## Response Format

Use this response structure before generating the image:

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

Then generate the infographic image immediately.

## Image Prompt Template

Use this template internally and fill it with the structured content:

```text
Create a single-panel, highly scannable hand-drawn infographic in a vintage American comic style.

Canvas and mood: cream-colored lightly textured vintage paper background, soft muted colors, cute clean hand-drawn line art, gentle ink outlines, subtle decorative stars and sparkles.

Layout: [choose one varied layout: central metaphor with callouts / timeline / funnel / map / control room / lab table / courtroom / before-after split / dashboard grid only if appropriate] with [3 or 4] clearly separated modules, each labeled with a circled number where useful. Use hand-drawn dashed connector lines and small arrows to show relationships. Keep generous whitespace and readable hierarchy. Do not use three equal-width card columns unless comparison is the main idea.

Main title: "[title]"
Subtitle: "[subtitle if useful]"

Module 1: "[short title]"
Visual metaphor: [specific drawable metaphor]
Bullets: "[short bullet 1]" and "[short bullet 2]"

Module 2: "[short title]"
Visual metaphor: [specific drawable metaphor]
Bullets: "[short bullet 1]" and "[short bullet 2]"

Module 3: "[short title]"
Visual metaphor: [specific drawable metaphor]
Bullets: "[short bullet 1]" and "[short bullet 2]"

[Module 4 if needed]

Typography: render all English text clearly and accurately, with hand-lettered but legible titles and bullets. No gibberish text. Avoid tiny text.

Watermark: add a small bottom-right watermark that reads "©Laputan Yao". It should be legible, understated, and padded from the image edges; no border box or placeholder. Keep key content away from this corner.

Composition: polished editorial infographic, balanced, charming, informative, easy to scan at a glance.
```
