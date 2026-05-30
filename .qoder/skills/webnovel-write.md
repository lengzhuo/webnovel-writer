# webnovel-write Skill — 产出可发布章节

## 触发命令
用户输入 `/webnovel-write <章号>` 时执行。

## 参数
- `<章号>`：要写的章节编号（正整数）
- `--fast`：轻量模式（跳过深度审查）
- `--minimal`：极简模式（仅起草 + 排版 + 提交）

## 完整流程（默认模式）

### 准备：预检
```bash
SCRIPTS_DIR="{project_root}/webnovel-writer/scripts"
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" --project-root "{project_root}" preflight
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" --project-root "{project_root}" placeholder-scan --format text
```

### 准备：刷新合同树
```bash
GENRE=$(python -X utf8 -c "import json,sys; s=json.load(open('${PROJECT_ROOT}/.webnovel/state.json',encoding='utf-8')); print(s.get('project',{}).get('genre',''))")
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" --project-root "{project_root}" story-system "{CHAPTER_GOAL}" --genre "${GENRE}" --chapter {chapter_num} --persist --emit-runtime-contracts --format both
```

### Step 1：Context Agent 生成写作任务书
调用 `webnovel-context-agent` subagent：
```
Task(
  subagent_type: "webnovel-context-agent",
  prompt: "chapter={chapter_num}; project_root={PROJECT_ROOT}; scripts_dir={SCRIPTS_DIR}"
)
```
Agent 输出五段写作任务书。

### Step 2：起草正文
只根据任务书起草。2000-2500 字默认。中文思维写作。

### Step 3：审查
调用 `webnovel-reviewer` subagent：
```
Task(
  subagent_type: "webnovel-reviewer",
  prompt: "chapter={chapter_num}; chapter_file={CHAPTER_FILE}; project_root={PROJECT_ROOT}; scripts_dir={SCRIPTS_DIR}"
)
```
然后落库：
```bash
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" --project-root "{project_root}" review-pipeline \
  --chapter {chapter_num} \
  --review-results "{PROJECT_ROOT}/.webnovel/tmp/review_results.json" \
  --metrics-out "{PROJECT_ROOT}/.webnovel/tmp/review_metrics.json" \
  --report-file "审查报告/第{chapter_num}章审查报告.md" \
  --save-metrics
```
blocking=true → 修复后重审，不进 Step 4。

### Step 4：润色
修复非 blocking issue → 风格适配 → 排版 → Anti-AI 终检。

### Step 5：提交
#### 5.1 调用 Data Agent
```
Task(
  subagent_type: "webnovel-data-agent",
  prompt: "chapter={chapter_num}; chapter_file={CHAPTER_FILE}; project_root={PROJECT_ROOT}; scripts_dir={SCRIPTS_DIR}"
)
```

#### 5.2 CHAPTER_COMMIT
```bash
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" --project-root "{project_root}" chapter-commit \
  --chapter {chapter_num} \
  --review-result "{PROJECT_ROOT}/.webnovel/tmp/review_results.json" \
  --fulfillment-result "{PROJECT_ROOT}/.webnovel/tmp/fulfillment_result.json" \
  --disambiguation-result "{PROJECT_ROOT}/.webnovel/tmp/disambiguation_result.json" \
  --extraction-result "{PROJECT_ROOT}/.webnovel/tmp/extraction_result.json"
```

#### 5.3 验证投影
检查 projection_status 五项（state/index/summary/memory/vector）全部 done 或 skipped。

### Step 6：Git 备份
```bash
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" --project-root "{project_root}" backup \
  --chapter {chapter_num} \
  --chapter-title "{title}"
```

## 充分性闸门
1. 正文文件存在且非空
2. 审查已落库（`--minimal` 除外）
3. blocking=true 必须停在 Step 3
4. accepted CHAPTER_COMMIT，projection 五项 done/skipped
5. chapter_status=committed
