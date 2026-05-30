# webnovel-plan Skill — 规划卷级大纲

## 触发命令
用户输入 `/webnovel-plan <卷号>` 时执行。

## 参数
- `<卷号>`：要规划的卷号（正整数）

## 执行流程

### Step 1: 确认项目状态
```bash
SCRIPTS_DIR="{project_root}/webnovel-writer/scripts"
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" --project-root "{project_root}" preflight
```

### Step 2: 读取项目设定
```bash
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" --project-root "{project_root}" memory-contract load-context --chapter 0
```
Read `.story-system/MASTER_SETTING.json` 获取世界观、力量体系、核心冲突。

### Step 3: 生成卷级规划
基于设定和题材模板，生成包含以下内容的大纲：
- 卷目标（一句话核心冲突）
- 章节列表（每章标题 + 一句话纲要）
- 关键情节节点（CBN/CPNs/CEN）
- 人物弧光规划
- 伏笔设置

### Step 4: 持久化
```bash
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" --project-root "{project_root}" story-system "{volume_goal}" --genre "{genre}" --volume {volume_num} --persist --emit-runtime-contracts --format both
```

### Step 5: 可选 — 拆文分析
如果用户提供了参考书，调用 `webnovel-deconstruction-agent` subagent 进行深度拆解。

### Step 6: 输出结果
展示卷级章节列表给用户确认。
