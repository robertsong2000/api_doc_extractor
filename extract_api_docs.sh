#!/bin/bash
# API 文档提取脚本
# 自动激活虚拟环境并运行提取工具

# 获取脚本所在目录（项目根目录）
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# 定义虚拟环境路径（相对于项目根目录）
VENV_PATH="$SCRIPT_DIR/.venv/bin/activate"

# 检查虚拟环境是否存在
if [ ! -f "$VENV_PATH" ]; then
    echo "❌ 错误: 虚拟环境不存在: $VENV_PATH"
    echo "请先创建虚拟环境:"
    echo "  cd $SCRIPT_DIR"
    echo "  python3 -m venv .venv"
    echo "  source .venv/bin/activate"
    echo "  pip install -r requirements.txt"
    exit 1
fi

# 激活虚拟环境
echo "🔧 激活虚拟环境..."
source "$VENV_PATH"

# 检查当前工作目录
CURRENT_DIR="$(pwd)"
SCRIPT_DIR_NAME="$(basename "$SCRIPT_DIR")"

# 如果在 docs 目录下执行，切换到项目根目录
if [ "$(basename "$CURRENT_DIR")" = "docs" ]; then
    echo "📂 检测到在 docs 目录下执行，切换到项目根目录..."
    cd "$SCRIPT_DIR"
elif [ "$CURRENT_DIR" != "$SCRIPT_DIR" ]; then
    echo "⚠️  当前目录不是项目根目录或 docs 目录"
    echo "📍 项目根目录: $SCRIPT_DIR"
    echo "📍 当前目录: $CURRENT_DIR"
    echo ""
    read -p "是否切换到项目根目录执行? (Y/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Nn]$ ]]; then
        cd "$SCRIPT_DIR"
    else
        echo "❌ 取消操作"
        exit 1
    fi
fi

# 运行提取工具
echo ""
echo "📚 开始提取 API 文档..."
echo ""
python3 "$SCRIPT_DIR/extract_api_docs.py" "$@"
