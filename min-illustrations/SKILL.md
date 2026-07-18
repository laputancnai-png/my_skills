---
name: min-illustrations
description: 生成 Min 个人数字人风格的中文正文配图。用于用户要求为中文文章、帖子、博客、Notion 文档、工作流文档、方法论、流程、结构、状态、隐喻或观点生成“怪诞”“数字人”“个人IP”“手绘”“正文配图”“文章插图”“配图建议”“shot list”“去标题/改图”等任务；默认使用 Min 个人数字人 IP、纯白手绘、少量红橙蓝批注、简洁清爽但天马行空的视觉风格。
---

# Min 个人数字人怪诞正文配图

## 核心定位

为中文文章设计和生成 16:9 横版正文配图。目标不是做商业插画、PPT 信息图或可爱卡通，而是把文章里的关键判断、流程、结构、状态或隐喻，变成一张清爽、怪诞、有创意、可读但不说明书的手绘解释图。

默认视觉 IP 是“个人数字人”：以 `assets/reference-digital-human-min-canonical.png` 作为唯一主参考。这个 canonical 当前应当与 `assets/reference-digital-human-min-nyc-lock.png` 一致，也就是用户确认“对的”纽约背景素描角色设定图。生成时必须锁住这张图里的脸型、圆角矩形眼镜、帽檐下刘海、克制微笑、松弛站姿、宽松白 T 恤、手表、拼接牛仔裤、厚底系带户外鞋、自然身高比例和纽约街头素描线条密度。固定识别元素是棒球帽正面写 `Min`，宽松 T 恤正面左胸带红色破碎滴血心标记。红心只允许出现在正面左胸，背面或其他位置绝不出现。数字人气质干净、松弛、认真、有一点冷幽默，必须参与画面的核心动作，不能只是站在旁边当装饰。

跨多张图生成时，Min 必须被当作同一个连续角色，而不是每张图重新发明的“戴 Min 帽子的人”。每一张生图提示词都要重复完整角色锁定信息：同一张脸型、圆角矩形眼镜、帽檐下黑色刘海、克制微笑和认真眼神、宽松白 T 恤版型、拼接牛仔裤、厚底系带户外鞋、简洁手表、自然比例和相同线条密度。不要只写“Min 帽子 + 红心”，这会让人物漂移。

## 先读这些参考

按任务需要读取，不要一次塞满上下文：

- `references/style-dna.md`：风格 DNA、颜色、文字、禁忌。
- `references/digital-human-ip.md`：个人数字人 IP 的形象、性格、动作库和禁忌。
- `references/composition-patterns.md`：结构类型、原创隐喻方法和反复刻规则。
- `references/prompt-template.md`：单张生图提示词模板。
- `references/qa-checklist.md`：生成后检查和迭代规则。
- `assets/examples/`：只作低频视觉校准，不进入默认生成路径。不要照抄这些案例的构图、物件或标注。

## 稳定生成工具

这个 skill 带两个低自由度脚本，批量生成时优先使用，避免每次临场重写 prompt：

- `scripts/build_min_prompt.py`：把单张 brief JSON 合成为完整生图 prompt，自动注入风格锁和角色一致性锁。
- `scripts/audit_min_batch.py`：检查图片数量、尺寸、文件大小，生成 contact sheet 和 JSON QA 报告，并强制留下人物一致性的人工检查项。

## 工作流

### 1. 消化正文

先读用户给的正文、链接、Notion 页面、Markdown 文件或截图内容。提炼：

- 核心观点是什么
- 哪些段落承担认知转折
- 哪些内容适合用图解释
- 哪些地方只适合文字，不需要图

不要平均配图。优先选择“认知锚点”，例如：核心判断、两个断点、输入输出闭环、分流、前后对比、一鱼多吃、承接路径、常见坑、角色状态变化。

### 2. 先出配图策略

如果用户只是说“分析怎么配图 / 思考哪些地方需要配图”，先给 shot list。每张图写清楚：

- 放在哪个段落后
- 图的主题
- 核心意思
- 结构类型
- 数字人在图里做什么
- 建议元素
- 建议中文标注词

默认 4-8 张。文章很短时 1-3 张；长文也不要轻易超过 9 张。够用就好，避免把正文做成画册。

### 3. 单张生成

如果用户明确要求“生成 / 输出 / 做图 / 帮我生成”，不要停下来等确认；用内置 `image_gen` 每张单独生成。不要把多张图拼在一张里。

真实生图是硬要求。不能用本地 PIL、SVG、canvas、matplotlib、截图、模板线稿、简笔人加图标、或旧图复用来冒充 Min 配图；如果 `image_gen` 不可用或失败，直接说明失败并停止，不要产出占位图。

每张图只讲一个核心结构。提示词必须包含：

- 16:9 横版中文正文配图
- 纯白背景
- 黑色手绘线稿
- 少量红色/橙色/蓝色中文手写批注
- 大量留白
- 个人数字人作为核心动作主体
- 角色一致性锁定：这是同一个 recurring Min，不是新角色。使用 `assets/reference-digital-human-min-canonical.png` / `assets/reference-digital-human-min-nyc-lock.png` 作为角色外观主参考，保持约 90% 接近；明确锁定同一张年轻男性脸型、圆角矩形轻量眼镜、帽檐下黑色刘海、克制微笑和认真眼神、运动棒球帽正面手写 `Min`、宽松白 T 恤版型、正面左胸红色破碎滴血心、简洁手表、拼接纹理牛仔裤、厚底系带户外鞋、自然身高比例和纽约街头素描线条密度。参考图里的 Times Square 背景、品牌 logo、英文 callout 不要复刻；帽子上的品牌标必须替换成 `Min`。如果人物背面可见，背后保持干净，不画红心
- 禁止 PPT、商业插画、幼稚可爱、复杂架构、左上角类型标题

批量文章配图或视频分镜时，不要手写完整 prompt。先为每张图写一个 brief JSON，再用脚本生成标准 prompt：

```bash
python3 /home/yufengw/.codex/skills/min-illustrations/scripts/build_min_prompt.py \
  --brief-json build/min_briefs/01.json \
  --output build/min_prompts/01.txt
```

brief JSON 字段固定为：

```json
{
  "theme": "一句话主题",
  "structure_type": "概念隐喻",
  "core_idea": "这张图要解释的核心意思",
  "visual_metaphor": "具体低科技隐喻",
  "digital_human_action": "Min 正在做的核心动作",
  "suggested_elements": ["元素1", "元素2", "元素3"],
  "chinese_labels": ["短标签1", "短标签2", "短标签3"]
}
```

把生成的 `build/min_prompts/NN.txt` 原样用于 `image_gen`。如果需要临场增补，只能增补当前 beat 的具体物件或动作，不要删掉脚本里的 Visual DNA、Recurring IP character、Character consistency lock 或 Constraints。

不要复刻过往案例。案例只提供风格密度、留白和角色参与方式，不能直接复用“传送带断点 / 角色拉线 / 素材鱼 / 盖章工具箱 / 常见坑路径”等已有构图，除非用户明确要求复刻某张图。每次都要从当前文章重新发明一个奇怪但成立的隐喻。

### 4. 检查与迭代

生成后检查 `references/qa-checklist.md`。如果出现以下问题，优先重生成或局部编辑：

- 数字人只是装饰
- 数字人和同批其他图不像同一个人，只保留了帽子或红心但脸、眼镜、服装廓形、鞋、比例明显漂移
- 画面太满
- 太像流程图/PPT
- 中文太多或错字严重
- 左上角出现“常见坑/流程图/系统架构图”等标题
- 画风太可爱、幼稚、死板
- 背景不是干净白底

多张图必须运行批量 QA：

```bash
python3 /home/yufengw/.codex/skills/min-illustrations/scripts/audit_min_batch.py \
  --image-dir images \
  --expected-count 10 \
  --contact-sheet output/image_contact_sheet.jpg \
  --report build/min_image_audit.json
```

打开 contact sheet 逐张看。脚本只能检查客观文件属性，不能替代视觉判断；如果整批图看起来像“几位戴同款帽子的人”，必须重生成漂移的图片，不能进入视频合成。

### 5. 保存交付

如果用户在 workspace 内工作，把最终图复制到：

```text
assets/<article-slug>-illustrations/
```

按顺序命名：

```text
01-topic-name.png
02-topic-name.png
```

保留原始生成文件，不要覆盖已有资产，除非用户明确要求替换。

## 输出口径

生成前的策略输出要短而准。生成后的交付要包含：

- 生成了几张
- 每张图的用途
- 保存路径
- 哪些图最稳，哪些图是可选

不要长篇解释风格理论；让图自己说话。
