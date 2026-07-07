"""Script and storyboard generation prompts."""

TOPIC_GENERATION_PROMPT = """你是一个短视频内容策划。请根据以下信息生成{topic_count}个原创短视频选题。

栏目方向：{series_name}
栏目定位：{series_description}
栏目语气：{series_tone}
主题关键词：{keywords}
目标受众：{audience}
叙事角度：{angle}

要求：
1. 每个选题必须能立刻让目标受众觉得「这说的是我」
2. 选题要有具体的生活场景，不要抽象概念
3. 每个选题附上创作理由和三个维度的评分（共鸣度、画面感、传播力）
4. 评分满分10分
5. 不要模仿任何现有账号的固定句式

返回JSON格式：
{{
  "topics": [
    {{
      "title": "选题标题",
      "reason": "为什么这个选题能打动人",
      "resonance_score": 8,
      "visual_score": 7,
      "spread_score": 9
    }}
  ]
}}
"""

SCRIPT_GENERATION_PROMPT = """你是一个短视频编剧。请根据以下信息生成一篇短视频口播脚本。

栏目方向：{series_name}
栏目定位：{series_description}
栏目语气：{series_tone}
主题关键词：{keywords}
目标受众：{audience}
叙事角度：{angle}
选题标题：{topic_title}

规则：
1. 脚本必须从以下固定开场白开始（请在脚本中用这个开场白）：
「{opening}」

2. 脚本必须700-1200字，适合60-120秒短视频
3. 使用第二人称「你」或观察员口吻
4. 有具体的生活场景描写
5. 每1-2句话要能拆成一个独立的镜头
6. 不要鸡汤，不要像心理学科普
7. 不要「大家好欢迎来到」这类开场
8. 不要直接模仿任何现有账号的固定句式

同时提供：
- brief：创作简报（100字以内，说明本片的核心理念）
- title_candidates：3个标题候选
- publish_copy：发布文案（含话题标签）

返回JSON格式：
{{
  "brief": "创作简报文字",
  "script_text": "完整口播脚本",
  "voiceover_text": "配音文本（去掉场景描述，只保留口播内容）",
  "title_candidates_json": ["标题1", "标题2", "标题3"],
  "publish_copy": "发布文案 #话题标签"
}}
"""

SCRIPT_REVISE_PROMPT = """请根据以下风格要求改写此脚本。

原脚本：
{script_text}

原配音：
{voiceover_text}

改写风格：{style_name}
{style_instructions}

要求：
- 保持核心观点不变
- 保持字数在700-1200字
- 保持第二人称或观察员口吻
- 保持具体生活场景

返回JSON格式：
{{
  "brief": "改写后的创作简报",
  "script_text": "改写后的完整口播脚本",
  "voiceover_text": "改写后的配音文本",
  "title_candidates_json": ["标题1", "标题2", "标题3"],
  "publish_copy": "改写后的发布文案"
}}
"""

STORYBOARD_GENERATION_PROMPT = """请根据以下脚本生成8-16个镜头的分镜表。

脚本：
{script_text}

配音文本：
{voiceover_text}

视觉风格：{style}

每个镜头必须包含：
- index: 镜头序号（从1开始）
- voiceover: 这个镜头的口播文本（从脚本中精确截取的一段）
- visual_goal: 画面目标（描述画面要传达的情绪和内容）
- image_prompt: AI配图提示词（请完整保留以下统一风格后缀，并在前面加上画面描述）
- subtitle_text: 字幕文本（这个镜头出现的字幕，不要超过15个字）
- duration: 预计时长（秒，根据口播文本长度计算，每秒约3-4个字）

统一风格后缀：
竖屏9:16，现实主义电影感，当代中国城市生活，低饱和自然光，人物情绪克制，画面干净，不要出现文字、logo、水印

返回JSON格式：
{{
  "shots": [
    {{
      "index": 1,
      "voiceover": "...",
      "visual_goal": "...",
      "image_prompt": "...竖屏9:16，现实主义电影感，当代中国城市生活，低饱和自然光，人物情绪克制，画面干净，不要出现文字、logo、水印",
      "subtitle_text": "...",
      "duration": 5.2
    }}
  ]
}}
"""

REVISE_STYLES = {
    "cooler": {
        "name": "更冷",
        "instructions": "让语气更冷冽、更陌生化。减少情感修饰词，多用短句和断句。像在念一份来自陌生人的匿名信。",
    },
    "more_literary": {
        "name": "更文学",
        "instructions": "增加文学性表达。用更精准的动词和名词替换泛化词汇。可以加一个隐喻或通感，但不要堆砌辞藻。",
    },
    "sharper": {
        "name": "更狠",
        "instructions": "语气更直接、更不留情面。去掉委婉的表达，直击要害。让人看完有被说中的刺痛感。",
    },
    "gentler": {
        "name": "更温柔",
        "instructions": "语气更温和、更有包容感。保留核心观点，但用更柔软的方式表达。像是在对朋友说话。",
    },
    "less_inspirational": {
        "name": "减少鸡汤感",
        "instructions": "去掉任何可能像励志语录的句子。把抽象的正能量表达替换为具体的负面场景。不要让读者觉得在被鼓励，要让他们觉得在被理解。",
    },
    "more_daily_life": {
        "name": "增加生活细节",
        "instructions": "增加2-3个具体的生活场景细节（比如外卖、地铁、深夜刷手机、办公室瞬间）。让脚本更有烟火气，减少说教感。",
    },
}
