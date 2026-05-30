# webnovel-init Skill — 初始化小说项目

## 触发命令
用户输入 `/webnovel-init` 时执行。

## 执行流程

### Step 1: 运行初始化脚本
```bash
SCRIPTS_DIR="{project_root}/webnovel-writer/scripts"
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" init
```
或直接：
```bash
python -X utf8 "${SCRIPTS_DIR}/init_project.py"
```

### Step 2: 引导用户填写
- 书名
- 作者名
- 题材（从 37 个模板中选择）
- 主角姓名和核心设定
- 世界观基调

### Step 3: 验证项目初始化
检查以下目录/文件是否生成：
- `.story-system/MASTER_SETTING.json`
- `volumes/`
- `chapters/`（可空）
- `.webnovel/state.json`
- `.env.example`

### Step 4: 引导 RAG 配置
告知用户需要在项目根目录创建 `.env` 并填写 API Key：
```env
EMBED_BASE_URL=https://api-inference.modelscope.cn/v1
EMBED_MODEL=Qwen/Qwen3-Embedding-8B
EMBED_API_KEY=your_embed_api_key
RERANK_BASE_URL=https://api.jina.ai/v1
RERANK_MODEL=jina-reranker-v3
RERANK_API_KEY=your_rerank_api_key
```

### Step 5: 输出结果
告知用户初始化完成，并提示下一步可执行 `/webnovel-plan 1` 开始规划。
