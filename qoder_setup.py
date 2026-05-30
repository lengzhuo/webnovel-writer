#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Webnovel Writer — Qoder 快速启动脚本

用法：
  python qoder_setup.py [--project-root <路径>]

该脚本会自动：
1. 检测 Python 环境
2. 安装依赖
3. 创建 .env.example
4. 输出 Qoder 配置指引
"""

import os
import subprocess
import sys
from pathlib import Path


def find_project_root() -> Path:
    """从当前目录或脚本所在目录查找项目根目录（含 webnovel-writer/scripts 的目录）"""
    candidates = [
        Path.cwd(),
        Path(__file__).resolve().parent,
    ]
    for candidate in candidates:
        scripts_dir = candidate / "webnovel-writer" / "scripts"
        if scripts_dir.is_dir():
            return candidate
    # 向上搜索
    for candidate in candidates:
        for parent in candidate.parents:
            if (parent / "webnovel-writer" / "scripts").is_dir():
                return parent
    return Path.cwd()


def check_python() -> bool:
    """检查 Python 版本 >= 3.10"""
    v = sys.version_info
    if v.major < 3 or (v.major == 3 and v.minor < 10):
        print(f"[FAIL] Python >= 3.10 需要，当前是 {v.major}.{v.minor}.{v.micro}")
        return False
    print(f"[OK] Python {v.major}.{v.minor}.{v.micro}")
    return True


def install_deps(project_root: Path) -> bool:
    """安装 Python 依赖"""
    req_file = project_root / "requirements.txt"
    if not req_file.exists():
        print(f"[SKIP] requirements.txt 未找到: {req_file}")
        return True
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", str(req_file)],
            check=True, capture_output=True, text=True,
        )
        print(f"[OK] 依赖安装完成")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[FAIL] 依赖安装失败: {e.stderr[:200]}")
        return False


def create_env_example(project_root: Path):
    """创建 .env.example 文件"""
    env_example = project_root / ".env.example"
    if env_example.exists():
        print(f"[SKIP] .env.example 已存在")
        return
    content = """# Webnovel Writer — RAG 配置
# 复制为 .env 并填写 API Key

EMBED_BASE_URL=https://api-inference.modelscope.cn/v1
EMBED_MODEL=Qwen/Qwen3-Embedding-8B
EMBED_API_KEY=your_embed_api_key_here

RERANK_BASE_URL=https://api.jina.ai/v1
RERANK_MODEL=jina-reranker-v3
RERANK_API_KEY=your_rerank_api_key_here
"""
    env_example.write_text(content, encoding="utf-8")
    print(f"[OK] .env.example 已创建")


def print_qoder_guide(project_root: Path):
    """输出 Qoder 使用指引"""
    scripts_dir = project_root / "webnovel-writer" / "scripts"
    print()
    print("=" * 60)
    print("  Webnovel Writer — Qoder 适配完成")
    print("=" * 60)
    print()
    print("  Python 后端就绪:")
    print(f"    python {scripts_dir}/webnovel.py --help")
    print()
    print("  Subagents 已注册:")
    for agent in [
        "webnovel-context-agent",
        "webnovel-reviewer",
        "webnovel-data-agent",
        "webnovel-deconstruction-agent",
    ]:
        print(f"    .qoder/agents/{agent}.md")
    print()
    print("  Skills 参考文件:")
    for skill in [
        "webnovel-init",
        "webnovel-plan",
        "webnovel-write",
        "webnovel-review",
        "webnovel-ops",
    ]:
        print(f"    .qoder/skills/{skill}.md")
    print()
    print("  初始化书项目:")
    print(f"    python {scripts_dir}/webnovel.py init")
    print()
    print("  启动创作:")
    print("    1. /webnovel-init     → 初始化项目")
    print("    2. /webnovel-plan 1   → 规划第1卷")
    print("    3. /webnovel-write 1  → 写第1章")
    print("    4. /webnovel-review 1 → 审查第1章")
    print()
    print("  Dashboard:")
    print(f"    python {scripts_dir}/../../dashboard/server.py")
    print(f"    → http://localhost:8765")
    print()
    print("=" * 60)


def main():
    project_root = find_project_root()
    print(f"项目根目录: {project_root}")
    print()

    all_ok = True
    all_ok &= check_python()
    all_ok &= install_deps(project_root)
    create_env_example(project_root)
    print_qoder_guide(project_root)

    if not all_ok:
        print("[WARN] 部分检查未通过，请查看上方详细信息。")
        sys.exit(1)
    print("[DONE] 设置完成！")


if __name__ == "__main__":
    main()
