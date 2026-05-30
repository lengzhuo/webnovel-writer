# webnovel-query/status/dashboard Skill — 查询与运维

## webnovel-query — 查询运行时状态

### 触发命令
`/webnovel-query <关键词>`

### 执行
```bash
SCRIPTS_DIR="{project_root}/webnovel-writer/scripts"
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" --project-root "{project_root}" memory-contract query --keyword "{keyword}"
```

## webnovel-status — 查看项目健康状态

### 触发命令
`/webnovel-status`

### 执行
```bash
SCRIPTS_DIR="{project_root}/webnovel-writer/scripts"
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" --project-root "{project_root}" status
```

## webnovel-dashboard — 启动可视化面板

### 触发命令
`/webnovel-dashboard`

### 执行
```bash
SCRIPTS_DIR="{project_root}/webnovel-writer/scripts"
python -X utf8 "${SCRIPTS_DIR}/../../dashboard/server.py" --project-root "{project_root}"
```
面板默认运行在 http://localhost:8765。

## webnovel-learn — 从会话中提取写作模式

### 触发命令
`/webnovel-learn <内容>`

### 执行
```bash
SCRIPTS_DIR="{project_root}/webnovel-writer/scripts"
python -X utf8 "${SCRIPTS_DIR}/webnovel.py" --project-root "{project_root}" project-memory learn --content "{content}"
```
