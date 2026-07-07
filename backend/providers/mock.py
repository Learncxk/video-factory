"""Mock LLM provider for development without API keys."""

import json
import random

from .base import LLMProvider


MOCK_TOPICS = [
    {
        "title": "你是一个永远在准备的人",
        "reason": "很多人的人生状态是'等我准备好了再开始'，这个选题切中大量拖延型人格的痛点。",
        "resonance_score": 9,
        "visual_score": 7,
        "spread_score": 8,
    },
    {
        "title": "过度共情者的自我保护机制",
        "reason": "高敏感人群的日常内耗，几乎每个共情者都能从中看到自己。",
        "resonance_score": 9,
        "visual_score": 6,
        "spread_score": 9,
    },
    {
        "title": "讨好型人格的隐秘成本核算",
        "reason": "用经济学视角拆解讨好行为，既理性又戳心。",
        "resonance_score": 8,
        "visual_score": 7,
        "spread_score": 8,
    },
    {
        "title": "那个总在解释自己的人",
        "reason": "过度解释是一种防御，选题角度新颖，容易引发讨论。",
        "resonance_score": 8,
        "visual_score": 8,
        "spread_score": 7,
    },
    {
        "title": "完美主义者的暂停键坏了",
        "reason": "完美主义不是追求卓越，而是害怕犯错。角度适合快速视频传播。",
        "resonance_score": 9,
        "visual_score": 7,
        "spread_score": 8,
    },
    {
        "title": "内心戏太多的人如何停止脑内小剧场",
        "reason": "涵盖了大部分内向者的日常，共鸣感极强。",
        "resonance_score": 8,
        "visual_score": 6,
        "spread_score": 9,
    },
]

MOCK_SCRIPT = """如果你的大脑里装着一套很旧的自动系统，它可能一直在替你运行一个程序：「我不够好」。

这个程序什么时候被安装的，你已经不记得了。可能是七岁那年，你举着考了98分的试卷回家，家长说「那两分是怎么丢的」。可能是十五岁，你暗恋的人随口说你「有点胖」，你记了十年。

总之它一直在后台运行，占内存，耗电量，让你的系统常年卡顿。

每次你做成一件事，这个程序就会跳出来说：「这次只是运气。」每次你搞砸了什么，它立刻说：「你看，我说了吧。」

你以为这是你的声音，其实这是一段循环播放的老旧录音。你从来没有问过自己：这个声音是谁装进来的？它凭什么占用你这么多算力？

试着做一个小实验：下次这个声音响起来的时候，不要反驳它，也不要相信它。你就说一句：「哦，又是你啊。」然后继续做你该做的事。

你会发现，当你不再和它辩论，它反而慢慢安静了。那不是你的声音。那只是一段需要被卸载的旧程序。"""

MOCK_VOICEOVER = "如果你的大脑里装着一套很旧的自动系统，它可能一直在替你运行一个程序：我不够好。这个程序什么时候被安装的，你已经不记得了..."

MOCK_SHOTS = [
    {
        "index": 1,
        "voiceover": "如果你的大脑里装着一套很旧的自动系统，它可能一直在替你运行一个程序：「我不够好」。",
        "visual_goal": "一个人坐在电脑前，屏幕上是密密麻麻的系统界面，特写脸上的沉思表情",
        "image_prompt": "竖屏9:16，现实主义电影感，当代中国城市生活，低饱和自然光，人物情绪克制，画面干净，不要出现文字、logo、水印",
        "subtitle_text": "如果你的大脑里装着一套很旧的自动系统",
        "duration": 5.0,
    },
    {
        "index": 2,
        "voiceover": "这个程序什么时候被安装的，你已经不记得了。可能是七岁那年，你举着考了98分的试卷回家，家长说「那两分是怎么丢的」。",
        "visual_goal": "闪回：小孩举着试卷，家长模糊的面孔，画面偏冷色调",
        "image_prompt": "竖屏9:16，现实主义电影感，当代中国城市生活，低饱和自然光，人物情绪克制，画面干净，不要出现文字、logo、水印",
        "subtitle_text": "这个程序什么时候被安装的",
        "duration": 6.0,
    },
    {
        "index": 3,
        "voiceover": "可能是十五岁，你暗恋的人随口说你「有点胖」，你记了十年。",
        "visual_goal": "少年背影站在教室窗边，模糊的青春场景，阳光从侧面打进来",
        "image_prompt": "竖屏9:16，现实主义电影感，当代中国城市生活，低饱和自然光，人物情绪克制，画面干净，不要出现文字、logo、水印",
        "subtitle_text": "你记了十年",
        "duration": 4.0,
    },
    {
        "index": 4,
        "voiceover": "总之它一直在后台运行，占内存，耗电量，让你的系统常年卡顿。",
        "visual_goal": "手机或电脑弹出无数通知窗口，手忙脚乱关不掉",
        "image_prompt": "竖屏9:16，现实主义电影感，当代中国城市生活，低饱和自然光，人物情绪克制，画面干净，不要出现文字、logo、水印",
        "subtitle_text": "占内存，耗电量，让你的系统常年卡顿",
        "duration": 5.0,
    },
    {
        "index": 5,
        "voiceover": "每次你做成一件事，这个程序就会跳出来说：「这次只是运气。」",
        "visual_goal": "人在工位上收到奖金或夸奖，表情不是高兴而是不安",
        "image_prompt": "竖屏9:16，现实主义电影感，当代中国城市生活，低饱和自然光，人物情绪克制，画面干净，不要出现文字、logo、水印",
        "subtitle_text": "这次只是运气",
        "duration": 4.5,
    },
    {
        "index": 6,
        "voiceover": "每次你搞砸了什么，它立刻说：「你看，我说了吧。」",
        "visual_goal": "深夜一个人坐在床边，台灯昏暗，地上散落着纸团",
        "image_prompt": "竖屏9:16，现实主义电影感，当代中国城市生活，低饱和自然光，人物情绪克制，画面干净，不要出现文字、logo、水印",
        "subtitle_text": "你看，我说了吧",
        "duration": 4.0,
    },
    {
        "index": 7,
        "voiceover": "你以为这是你的声音，其实这是一段循环播放的老旧录音。",
        "visual_goal": "老式录音机的特写，磁带缓缓转动，画面有点颗粒感",
        "image_prompt": "竖屏9:16，现实主义电影感，当代中国城市生活，低饱和自然光，人物情绪克制，画面干净，不要出现文字、logo、水印",
        "subtitle_text": "这是一段循环播放的老旧录音",
        "duration": 4.5,
    },
    {
        "index": 8,
        "voiceover": "你从来没有问过自己：这个声音是谁装进来的？它凭什么占用你这么多算力？",
        "visual_goal": "人物对着镜中的自己，眼神带着审视和疑问",
        "image_prompt": "竖屏9:16，现实主义电影感，当代中国城市生活，低饱和自然光，人物情绪克制，画面干净，不要出现文字、logo、水印",
        "subtitle_text": "它凭什么占用你这么多算力",
        "duration": 5.0,
    },
    {
        "index": 9,
        "voiceover": "试着做一个小实验：下次这个声音响起来的时候，不要反驳它，也不要相信它。",
        "visual_goal": "安静的书桌，一杯茶，一只手轻轻按在桌面上",
        "image_prompt": "竖屏9:16，现实主义电影感，当代中国城市生活，低饱和自然光，人物情绪克制，画面干净，不要出现文字、logo、水印",
        "subtitle_text": "不要反驳它，也不要相信它",
        "duration": 5.0,
    },
    {
        "index": 10,
        "voiceover": "你就说一句：「哦，又是你啊。」然后继续做你该做的事。",
        "visual_goal": "人物微微摇头一笑，继续低头写字或工作，画面温暖起来",
        "image_prompt": "竖屏9:16，现实主义电影感，当代中国城市生活，低饱和自然光，人物情绪克制，画面干净，不要出现文字、logo、水印",
        "subtitle_text": "哦，又是你啊",
        "duration": 4.5,
    },
    {
        "index": 11,
        "voiceover": "你会发现，当你不再和它辩论，它反而慢慢安静了。那不是你的声音。那只是一段需要被卸载的旧程序。",
        "visual_goal": "阳光洒在脸上的特写，人物闭眼，表情从紧绷到松弛",
        "image_prompt": "竖屏9:16，现实主义电影感，当代中国城市生活，低饱和自然光，人物情绪克制，画面干净，不要出现文字、logo、水印",
        "subtitle_text": "那只是一段需要被卸载的旧程序",
        "duration": 6.0,
    },
]


class MockProvider(LLMProvider):
    """Mock provider returning template content. No API key needed."""

    async def generate_text(self, system_prompt: str, user_prompt: str) -> str:
        return MOCK_SCRIPT

    async def generate_json(self, system_prompt: str, user_prompt: str) -> dict:
        # Simulate different responses based on system prompt + user prompt content
        combined = (system_prompt + " " + user_prompt).lower()

        # Topic generation: "共鸣度" is a dimension name unique to the topic gen prompt
        if "共鸣度" in combined:
            return {"topics": random.sample(MOCK_TOPICS, min(6, len(MOCK_TOPICS)))}

        # Storyboard generation: look for storyboard-specific markers
        if "分镜表" in combined or ("镜头" in combined and "voiceover" in combined and "visual_goal" in combined):
            return {"shots": MOCK_SHOTS}

        # Script revision: check for revise-specific content
        if "改写风格" in combined or "style_name" in combined or "style_instructions" in combined:
            return {
                "script_text": MOCK_SCRIPT.replace("我不够好", "我配不上"),
                "brief": "改写版：更冷冽的语气",
                "voiceover_text": MOCK_VOICEOVER,
                "title_candidates_json": json.dumps(["你的大脑里装着一套旧系统", "卸载你心里的那个旧程序"]),
                "publish_copy": "你最大的问题不是不够好，是你一直相信那个说你不够好的声音。#人格说明书",
            }

        # Default: script generation
        return {
            "brief": "创作简报：关于内在批评声音的来源与应对",
            "script_text": MOCK_SCRIPT,
            "voiceover_text": MOCK_VOICEOVER,
            "title_candidates_json": json.dumps(["你的大脑里有一套旧系统", "那个说你不好的声音不是你的"]),
            "publish_copy": "那不是你的声音，那只是一段需要被卸载的旧程序。#人格说明书",
        }
