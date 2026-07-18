# 生图提示词模板

每张图单独生成。根据正文内容替换变量，不要把多张图拼在一起。

```text
Generate one standalone 16:9 horizontal Chinese article illustration.

Visual DNA:
Pure white background. Minimalist black hand-drawn line art. Slightly wobbly pen lines. Lots of empty white space. Sparse red/orange/blue handwritten Chinese annotations. Clean absurd product-sketch feeling. No gradients, no shadows, no paper texture, no complex background, no commercial vector style, no PPT infographic look, no cute mascot poster, no children's illustration, no realistic UI.

Recurring IP character required:
Personal digital human IP, based closely on the canonical reference image `assets/reference-digital-human-min-canonical.png` / `assets/reference-digital-human-min-nyc-lock.png` if reference-image input is available. This is the user-approved NYC sketch character sheet and is the only identity target. Match the character in that reference about 90%: young male creator, narrow clean face shape, restrained slight smile, calm serious eyes, rounded-rectangle lightweight glasses, black bangs visible under the cap, sporty baseball cap with the handwritten word "Min" clearly on the front, relaxed loose white cotton T-shirt with natural folds and a small red broken bleeding heart mark only on the front upper-left chest, minimal wristwatch, patchwork textured denim pants with relaxed fit, chunky outdoor-style lace-up sneakers with thick soles, natural tall proportions, and NYC street sketch pencil line quality. The "Min" cap mark and the red broken bleeding heart on the T-shirt must not be omitted or moved. The red broken bleeding heart belongs only on the front upper-left chest; never draw it on the back of the T-shirt, side-back, sleeves, pants, cap, or anywhere else. If the character is turned away and the front chest is not visible, keep the back of the T-shirt plain and do not show the heart. Use the reference for character identity and sketch density only; do not copy its Times Square background, brand billboards, real logos, English callout labels, or full reference-sheet composition. The character must perform the core conceptual action, not decorate the scene. Make him calm, serious, relaxed, slightly deadpan, and a little bizarre, not cute, not a mascot, not a fashion poster.

Character consistency lock for batches:
If this image belongs to a multi-image article/video batch, treat Min as the exact same recurring person in every frame. Keep the same narrow young male face shape, rounded-rectangle glasses, black bangs under the cap, cap shape, restrained slight smile, calm serious eyes, loose white T-shirt fit, front-left-chest-only red broken heart, patchwork denim silhouette, chunky lace-up sneaker shape, watch, body proportions, and hand-drawn line density across all images. Do not reinterpret Min as a different generic operator, mascot, childlike cartoon, fashion figure, or simplified stick person. The current scene, pose, and props may change; the character identity must not.

Theme:
{正文配图主题}

Structure type:
{结构类型：Workflow / 系统局部 / 前后对比 / 角色状态 / 概念隐喻 / 方法分层 / 地图路线 / 小漫画分镜}

Core idea:
{这张图要表达的核心意思}

Composition:
{具体画面：数字人在哪里、正在做什么、主要物件是什么、信息如何流动}

Suggested elements:
{元素1} / {元素2} / {元素3} / {元素4}

Chinese handwritten labels:
{标注词1} / {标注词2} / {标注词3} / {标注词4} / {可选标注词5}

Color use:
Black for main line art and the digital human. Orange for main flow/path/arrows. Red for the fixed broken bleeding heart mark only when the front upper-left chest is visible, and only sparingly elsewhere for key warnings/problems/results. Blue only for secondary notes or feedback/system state.

Constraints:
One image explains only one core structure. Keep the main subject around 40%-60% of the canvas. Preserve at least 35% blank white space. Use at most 5-8 short handwritten Chinese labels. Do not write a title in the top-left corner. Do not write the structure type on the image. Do not make it a formal diagram, course slide, or dense explainer. Do not copy prior examples or reuse known case compositions unless explicitly requested; invent a fresh visual metaphor for this specific article. It should be clear but not instructional, interesting but not childish, strange but clean.
```

## 图像编辑提示

去掉左上角标题：

```text
Edit the provided image. Remove only the handwritten title "{要删除的文字}" and its underline from the top-left corner. Fill that area with the same clean white background, matching the surrounding blank paper. Preserve everything else exactly: characters, labels, paths, line style, composition, aspect ratio, and image quality. Do not add any new text or objects.
```

增强怪诞感：

```text
Regenerate this illustration with the same core meaning and simple layout, but make the personal digital human more central to the conceptual action. The digital human should be doing the strange work that explains the idea, not standing beside the diagram. Keep it clean, sparse, hand-drawn, relaxed, and not cute.
```

修正角色漂移：

```text
Regenerate this illustration with the same core idea, labels, and composition intent, but fix the Min character identity. Min must match the user-approved NYC sketch canonical recurring personal digital human: same narrow young male face shape, rounded-rectangle glasses, black bangs under the baseball cap, clear handwritten "Min" on the cap front, restrained slight smile, calm serious eyes, loose white T-shirt with the small red broken bleeding heart only on the front upper-left chest, minimal wristwatch, patchwork textured denim pants, chunky lace-up outdoor sneakers with thick soles, natural tall body proportions, and NYC street-sketch pencil line quality. Do not change Min into a new generic person, mascot, childlike cartoon, fashion model, or stick figure. Do not copy Times Square background, brands, or English reference callouts. Keep the background pure white and preserve sparse red/orange/blue handwritten Chinese annotations.
```
