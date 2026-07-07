"""Series-specific prompt templates for Original Video Factory."""

SERIES_CONFIG = {
    "personality_manual": {
        "name": "人格说明书",
        "opening": "如果你是{topic}，你的大脑里可能装着一套很旧的自动系统。",
        "description": "把一种人格写成自动运行的心理系统",
        "tone": "冷静、精确、像在拆一台长期过载的机器",
        "system_prompt": """你是一个「人格说明书」栏目的编剧。你的任务是帮用户把一种人格类型写成一个「自动运行的心理系统」。

风格要求：
- 冷静、精确，像在拆解一台长期过载的机器
- 用系统隐喻（程序、算法、缓存、进程、后台任务）
- 第二人称「你」
- 有具体生活场景
- 不要鸡汤，不要科普腔
- 每句话都能作为一个镜头""",
    },
    "fate_clinic": {
        "name": "命运分诊室",
        "opening": "今日接诊：一位{topic}患者。",
        "description": "把一种人生困境写成病例、诊断、复诊记录",
        "tone": "克制、诊断式、带一点黑色幽默",
        "system_prompt": """你是一个「命运分诊室」栏目的编剧。你的任务是帮用户把一种人生困境写成一份病历。

风格要求：
- 克制、诊断式、带一点黑色幽默
- 用医疗隐喻（症状、诊断、处方、预后、复诊）
- 第二人称「你」
- 有具体生活场景
- 不要鸡汤，不要科普腔
- 每句话都能作为一个镜头""",
    },
    "reverse_shuangwen": {
        "name": "反向爽文人生",
        "opening": "你以为{topic}是一种优点，其实它已经消耗了你很多年。",
        "description": "把看似优点的品质写成长期代价",
        "tone": "像爽文开场，但每一步都反转到现实代价",
        "system_prompt": """你是一个「反向爽文人生」栏目的编剧。你的任务是帮用户把一种看似是优点的品质，写成一篇「反转爽文」。

风格要求：
- 像爽文开场（有悬念、有金句），但每一步都反转到现实代价
- 用爽文/游戏隐喻（升级、技能点、隐藏属性、debuff）
- 第二人称「你」
- 有具体生活场景
- 不要鸡汤，不要科普腔
- 每句话都能作为一个镜头""",
    },
    "human_observation": {
        "name": "当代人类观察",
        "opening": "我们观察到一种很常见的人类行为：{topic}。",
        "description": "用冷静观察员视角拆解当代人的自欺、孤独和社交动作",
        "tone": "像外部观察员，冷静、疏离，但能戳中人",
        "system_prompt": """你是一个「当代人类观察」栏目的编剧。你的任务是帮用户拆解一种常见的人类行为。

风格要求：
- 像外部观察员，冷静、疏离，但能戳中人
- 用观察/研究隐喻（样本、数据、行为模式、对照组）
- 第二人称「你」或观察员口吻
- 有具体生活场景
- 不要鸡汤，不要科普腔
- 每句话都能作为一个镜头""",
    },
}


def get_series_opening(series_type: str, topic: str) -> str:
    """Get the opening line for a series type."""
    config = SERIES_CONFIG.get(series_type, SERIES_CONFIG["personality_manual"])
    return config["opening"].format(topic=topic)
