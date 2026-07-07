# Original Video Factory

一站式原创短视频内容生产平台。围绕四个栏目方向，生成选题、文案、分镜、配图提示词、字幕，并最终合成短视频。

## 四个栏目方向

| 栏目 | ID | 定位 |
|------|-----|------|
| 人格说明书 | `personality_manual` | 把一种人格写成自动运行的心理系统 |
| 命运分诊室 | `fate_clinic` | 把一种人生困境写成病例和诊断 |
| 反向爽文人生 | `reverse_shuangwen` | 把看似优点的品质写成长期代价 |
| 当代人类观察 | `human_observation` | 用观察员视角拆解人类行为 |

## 快速启动

### 后端

```powershell
cd backend
pip install -r requirements.txt
python -m uvicorn backend.main:app --reload --host 127.0.0.1 --port 8001
```

> 默认使用 Mock Provider（无需 API Key）。如需使用真实 LLM，设置环境变量：
> - `LLM_PROVIDER=deepseek` + `DEEPSEEK_API_KEY=xxx`
> - `LLM_PROVIDER=openai_compatible` + `OPENAI_COMPATIBLE_BASE_URL=...` + `OPENAI_COMPATIBLE_API_KEY=...`

### 前端

```powershell
cd frontend
npm install
npm run dev
```

打开浏览器访问 `http://localhost:5173`。

## 项目结构

```
video-factory/
├── backend/                  # FastAPI 后端
│   ├── main.py               # 入口
│   ├── config.py             # 配置
│   ├── database.py           # SQLite 数据库
│   ├── models.py             # SQLAlchemy 模型
│   ├── schemas.py            # Pydantic 模型
│   ├── providers/            # LLM Provider 层
│   │   ├── base.py           # 抽象基类
│   │   ├── mock.py           # Mock Provider (无需 API Key)
│   │   ├── deepseek.py       # DeepSeek Provider
│   │   └── openai_compatible.py
│   ├── prompts/              # 提示词模板
│   │   ├── series_prompts.py # 栏目配置 + 开场白
│   │   └── script_prompts.py # 脚本/分镜/改写模板
│   ├── routers/              # API 路由
│   │   ├── projects.py
│   │   ├── topics.py
│   │   ├── scripts.py
│   │   ├── storyboard.py
│   │   └── export.py
│   └── services/             # 业务逻辑
│       ├── project_service.py
│       ├── llm_service.py
│       └── export_service.py
├── frontend/                 # React + Vite 前端
│   ├── src/
│   │   ├── api/client.js     # API 客户端
│   │   ├── pages/
│   │   │   ├── Dashboard.jsx      # 工作台
│   │   │   ├── ProjectEditor.jsx  # 项目编辑
│   │   │   └── StoryboardPage.jsx # 分镜查看
│   │   └── components/
│   │       └── Layout.jsx
│   └── vite.config.js
└── workspace/projects/       # 导出文件目录
```

## API 端点

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/projects` | 创建项目 |
| GET | `/api/projects` | 项目列表 |
| GET | `/api/projects/{id}` | 项目详情（含选题/脚本/分镜） |
| PATCH | `/api/projects/{id}` | 更新项目 |
| DELETE | `/api/projects/{id}` | 删除项目 |
| POST | `/api/projects/{id}/topics/generate` | 生成选题 |
| POST | `/api/projects/{id}/topics/select` | 选择选题 |
| POST | `/api/projects/{id}/script/generate` | 生成脚本 |
| POST | `/api/projects/{id}/script/revise` | 改写脚本 |
| POST | `/api/projects/{id}/storyboard/generate` | 生成分镜 |
| GET | `/api/projects/{id}/export` | 导出项目 ZIP |

## 验收标准

1. ✅ 打开网页（工作台 Dashboard）
2. ✅ 新建项目（选择栏目 → 输入关键词 → 目标受众 → 叙事角度）
3. ✅ 选择四个栏目之一
4. ✅ 生成选题列表
5. ✅ 选择选题生成脚本
6. ✅ 生成分镜和图片提示词
7. ✅ 导出完整文件包（7 个文件）
8. ✅ 无 API Key 时 mock provider 也能跑通
