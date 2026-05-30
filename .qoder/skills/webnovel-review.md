# webnovel-review Skill — 多维质量审查

## 触发命令
用户输入 `/webnovel-review <范围>` 时执行。

## 参数
- `<范围>`：章节范围，支持格式：
  - 单章：`5`
  - 范围：`1-5`
  - 多章逗号分隔：`1,3,5`

## 执行流程

### Step 1：确认项目状态
```bash
SCRIPTS_DIR="{project_root}/webnovel-writer/scripts"
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" --project-root "{project_root}" preflight
```

### Step 2：逐一审查章节
对范围内的每一章：
```
Task(
  subagent_type: "webnovel-reviewer",
  prompt: "chapter={chapter_num}; chapter_file={CHAPTER_FILE}; project_root={PROJECT_ROOT}; scripts_dir={SCRIPTS_DIR}"
)
```

### Step 3：审查落库
```bash
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" --project-root "{project_root}" review-pipeline \
  --chapter {chapter_num} \
  --review-results "{PROJECT_ROOT}/.webnovel/tmp/review_results.json" \
  --metrics-out "{PROJECT_ROOT}/.webnovel/tmp/review_metrics.json" \
  --report-file "审查报告/第{chapter_num}章审查报告.md" \
  --save-metrics
```

### Step 4：输出汇总报告
展示每章的六维评分汇总，标记 blocking issue。
