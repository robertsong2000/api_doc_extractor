#!/usr/bin/env python3
"""
API 文档提取工具

提取 LangChain、LangGraph、DeepAgents 等库的接口信息，
并生成 Markdown 文档，方便 AI 搜索查阅。

使用方法:
    # 方式 1: 从项目根目录执行
    source .venv/bin/activate
    python extract_api_docs.py

    # 方式 2: 从 docs 目录执行
    cd docs
    ../extract_api_docs.sh

    # 方式 3: 直接使用便捷脚本
    ./extract_api_docs.sh
"""

import os
import sys
import inspect
import importlib
import argparse
from pathlib import Path
from typing import Any, List, Dict, Set, Type, get_type_hints
from datetime import datetime
import ast


def find_project_root():
    """查找项目根目录（包含 .venv 或 pyproject.toml 的目录）"""
    current = Path.cwd()
    # 检查是否在 docs 目录下
    if current.name == "docs":
        parent = current.parent
        # 检查父目录是否有虚拟环境或项目文件
        if (parent / ".venv").exists() or (parent / "pyproject.toml").exists():
            return parent
    # 从当前目录向上查找
    for _ in range(3):  # 最多向上查找3层
        if (current / ".venv").exists() or (current / "pyproject.toml").exists():
            return current
        current = current.parent
    # 如果找不到，返回当前目录
    return Path.cwd()


# 在导入任何项目模块之前，确保在正确的目录
project_root = find_project_root()
os.chdir(project_root)

# 将项目根目录添加到 Python 路径
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))


class APIDocExtractor:
    """API 文档提取器"""

    def __init__(self, output_dir: str = "api_docs"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.visited: Set[str] = set()

    def is_private(self, name: str) -> bool:
        """判断是否为私有成员（以 _ 开头）"""
        return name.startswith('_')

    def get_function_signature(self, func: Any) -> str:
        """获取函数签名"""
        try:
            sig = inspect.signature(func)
            return str(sig)
        except Exception:
            return "()"

    def get_type_hints_safe(self, obj: Any) -> Dict[str, Any]:
        """安全地获取类型提示"""
        try:
            return get_type_hints(obj)
        except Exception:
            return {}

    def format_docstring(self, docstring: str | None, indent: str = "  ") -> str:
        """格式化文档字符串"""
        if not docstring:
            return ""

        lines = docstring.strip().split('\n')
        if len(lines) == 1:
            return lines[0]

        # 多行文档字符串，保持缩进
        formatted = []
        for line in lines:
            formatted.append(f"{indent}{line}")
        return '\n'.join(formatted)

    def extract_function_info(self, func: Any, name: str, module_name: str) -> Dict[str, Any]:
        """提取函数信息"""
        info: Dict[str, Any] = {
            "name": name,
            "type": "function",
            "module": module_name,
            "signature": self.get_function_signature(func),
            "docstring": self.format_docstring(inspect.getdoc(func)),
            "source_file": inspect.getsourcefile(func) or "",
        }

        # 获取类型提示
        try:
            hints = self.get_type_hints_safe(func)
            if hints:
                info["type_hints"] = {k: str(v) for k, v in hints.items()}
        except Exception:
            pass

        return info

    def extract_class_info(self, cls: Type, name: str, module_name: str) -> Dict[str, Any]:
        """提取类信息"""
        info: Dict[str, Any] = {
            "name": name,
            "type": "class",
            "module": module_name,
            "docstring": self.format_docstring(inspect.getdoc(cls)),
            "source_file": inspect.getsourcefile(cls) or "",
            "bases": [base.__name__ for base in cls.__bases__ if not self.is_private(base.__name__)],
            "methods": [],
            "properties": [],
            "attributes": [],
        }

        # 提取方法
        for member_name, member in inspect.getmembers(cls):
            if self.is_private(member_name):
                continue

            if inspect.isfunction(member) or inspect.ismethod(member):
                # 跳过继承的方法
                if hasattr(member, '__qualname__'):
                    method_info = self.extract_function_info(member, member_name, module_name)
                    info["methods"].append(method_info)
            elif isinstance(member, property):
                prop_info = {
                    "name": member_name,
                    "docstring": self.format_docstring(member.__doc__),
                }
                info["properties"].append(prop_info)
            elif not inspect.isclass(member) and not inspect.isfunction(member):
                # 普通属性
                attr_info = {
                    "name": member_name,
                    "type": type(member).__name__,
                }
                info["attributes"].append(attr_info)

        return info

    def extract_module_info(self, module_name: str, depth: int = 0, max_depth: int = 2) -> Dict[str, Any]:
        """提取模块信息"""
        if module_name in self.visited or depth > max_depth:
            return {}

        self.visited.add(module_name)

        try:
            module = importlib.import_module(module_name)
        except Exception as e:
            print(f"  ⚠ 无法导入模块 {module_name}: {e}")
            return {}

        info: Dict[str, Any] = {
            "name": module_name,
            "type": "module",
            "docstring": self.format_docstring(inspect.getdoc(module)),
            "file": getattr(module, '__file__', ''),
            "submodules": [],
            "classes": [],
            "functions": [],
            "constants": [],
        }

        # 获取模块的所有成员
        for name, obj in inspect.getmembers(module):
            if self.is_private(name):
                continue

            # 跳过导入的模块
            if inspect.ismodule(obj):
                obj_module = getattr(obj, '__name__', '')
                # 只处理同包下的子模块
                if obj_module.startswith(module_name):
                    if depth < max_depth:
                        sub_info = self.extract_module_info(obj_module, depth + 1, max_depth)
                        if sub_info:
                            info["submodules"].append(sub_info)
                continue

            try:
                obj_module = inspect.getmodule(obj)
                obj_module_name = getattr(obj_module, '__name__', '') if obj_module else ''

                # 只处理当前模块的成员
                if not obj_module_name.startswith(module_name):
                    continue

                if inspect.isclass(obj):
                    class_info = self.extract_class_info(obj, name, module_name)
                    info["classes"].append(class_info)

                elif inspect.isfunction(obj):
                    func_info = self.extract_function_info(obj, name, module_name)
                    info["functions"].append(func_info)

                elif inspect.isbuiltin(obj):
                    pass  # 跳过内置函数
                elif not callable(obj):
                    # 常量或变量
                    const_info = {
                        "name": name,
                        "type": type(obj).__name__,
                        "value": str(obj)[:100] if len(str(obj)) < 100 else f"{str(obj)[:100]}...",
                    }
                    info["constants"].append(const_info)

            except Exception as e:
                print(f"  ⚠ 处理 {module_name}.{name} 时出错: {e}")

        return info

    def generate_markdown(self, info: Dict[str, Any], level: int = 1) -> str:
        """生成 Markdown 文档"""
        md = []

        # 标题
        prefix = "#" * level
        name = info.get("name", "Unknown")
        info_type = info.get("type", "unknown")

        if info_type == "module":
            md.append(f"{prefix} 模块: `{name}`\n")
        elif info_type == "class":
            bases = info.get("bases", [])
            bases_str = f"({', '.join(bases)})" if bases else ""
            md.append(f"{prefix} 类: `{name}`{bases_str}\n")
        elif info_type == "function":
            md.append(f"{prefix} 函数: `{name}`\n")

        # 模块信息
        if info_type == "module":
            file_path = info.get("file", "")
            if file_path:
                md.append(f"**文件路径**: `{file_path}`\n")

            docstring = info.get("docstring", "")
            if docstring:
                md.append(f"\n**描述**:\n{docstring}\n")

        # 类信息
        elif info_type == "class":
            source_file = info.get("source_file", "")
            if source_file:
                md.append(f"**源文件**: `{source_file}`\n")

            docstring = info.get("docstring", "")
            if docstring:
                md.append(f"\n**描述**:\n{docstring}\n")

            # 属性
            attributes = info.get("attributes", [])
            if attributes:
                md.append(f"\n**属性**:\n")
                for attr in attributes:
                    md.append(f"- `{attr['name']}`: {attr['type']}\n")

            # 属性
            properties = info.get("properties", [])
            if properties:
                md.append(f"\n**特性 (Properties)**:\n")
                for prop in properties:
                    md.append(f"- `{prop['name']}`")
                    if prop.get("docstring"):
                        md.append(f" - {prop['docstring']}")
                    md.append("\n")

            # 方法
            methods = info.get("methods", [])
            if methods:
                md.append(f"\n**方法**:\n")
                for method in methods:
                    md.append(f"##### `{method['name']}{method['signature']}`\n")
                    if method.get("docstring"):
                        md.append(f"{method['docstring']}\n")
                    if method.get("type_hints"):
                        md.append(f"*类型提示*: {method['type_hints']}\n")

        # 函数信息
        elif info_type == "function":
            signature = info.get("signature", "")
            md.append(f"**签名**: `{name}{signature}`\n")

            source_file = info.get("source_file", "")
            if source_file:
                md.append(f"**源文件**: `{source_file}`\n")

            docstring = info.get("docstring", "")
            if docstring:
                md.append(f"\n**描述**:\n{docstring}\n")

            type_hints = info.get("type_hints", {})
            if type_hints:
                md.append(f"\n**类型提示**:\n")
                for param, hint in type_hints.items():
                    md.append(f"- `{param}`: {hint}\n")

        md.append("\n")

        # 子模块、子类、子函数
        if info_type == "module":
            # 子模块
            submodules = info.get("submodules", [])
            if submodules:
                md.append(f"\n## 子模块\n")
                for submod in submodules:
                    md.append(self.generate_markdown(submod, level + 2))

            # 类
            classes = info.get("classes", [])
            if classes:
                md.append(f"\n## 类\n")
                for cls in classes:
                    md.append(self.generate_markdown(cls, level + 2))

            # 函数
            functions = info.get("functions", [])
            if functions:
                md.append(f"\n## 函数\n")
                for func in functions:
                    md.append(self.generate_markdown(func, level + 2))

            # 常量
            constants = info.get("constants", [])
            if constants:
                md.append(f"\n## 常量\n")
                for const in constants:
                    md.append(f"- `{const['name']}` ({const['type']}): {const['value']}\n")

        return "".join(md)

    def extract_and_save(self, module_names: List[str], output_name: str | None = None):
        """提取多个模块的 API 并保存为 Markdown"""
        all_info: Dict[str, Any] = {
            "name": output_name or "API_Documentation",
            "type": "collection",
            "modules": [],
            "generated_at": datetime.now().isoformat(),
        }

        for module_name in module_names:
            print(f"\n{'='*60}")
            print(f"正在提取: {module_name}")
            print(f"{'='*60}")

            self.visited.clear()  # 清除访问记录
            module_info = self.extract_module_info(module_name)
            if module_info:
                all_info["modules"].append(module_info)  # type: ignore

        # 生成 Markdown
        print(f"\n{'='*60}")
        print("生成 Markdown 文档...")
        print(f"{'='*60}")

        md_content: List[str] = []
        md_content.append(f"# {all_info['name']}\n")
        md_content.append(f"\n**生成时间**: {all_info['generated_at']}\n")
        md_content.append(f"\n## 目录\n\n")

        # 生成目录
        for i, module_info in enumerate(all_info["modules"], 1):  # type: ignore
            module_name = module_info.get("name", "Unknown")
            md_content.append(f"{i}. [{module_name}](#{module_name.replace('.', '-').replace('_', '-')})\n")

        md_content.append("\n---\n\n")

        # 生成内容
        for module_info in all_info["modules"]:  # type: ignore
            md_content.append(self.generate_markdown(module_info, level=2))

        # 保存文件
        output_file = self.output_dir / f"{output_name or 'api_docs'}.md"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(''.join(md_content))

        print(f"\n✅ 文档已保存到: {output_file}")
        print(f"   文件大小: {output_file.stat().st_size / 1024:.2f} KB")


def main():
    """主函数"""
    # 定义要提取的库
    libraries = [
        ("langchain", "LangChain"),
        ("langchain_core", "LangChain Core"),
        ("langchain_openai", "LangChain OpenAI"),
        ("langchain_community", "LangChain Community"),
        ("langgraph", "LangGraph"),
        ("deepagents", "DeepAgents"),
        ("deepagents_cli", "DeepAgents CLI"),
    ]

    # 解析命令行参数
    parser = argparse.ArgumentParser(
        description="API 文档提取工具 - 提取 Python 库的接口信息并生成 Markdown 文档",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 列出所有可用模块
  python extract_api_docs.py --list

  # 提取单个模块
  python extract_api_docs.py --module langchain

  # 提取多个模块
  python extract_api_docs.py --module langchain langgraph

  # 提取所有可用模块
  python extract_api_docs.py --all

  # 指定输出目录
  python extract_api_docs.py --module langchain --output-dir my_docs

  # 交互式模式（不带参数运行）
  python extract_api_docs.py
        """
    )

    parser.add_argument(
        "-m", "--module",
        nargs="+",
        metavar="MODULE",
        help="指定要提取的模块名（可指定多个）"
    )

    parser.add_argument(
        "-a", "--all",
        action="store_true",
        help="提取所有可用的模块"
    )

    parser.add_argument(
        "-o", "--output-dir",
        default="api_docs",
        metavar="DIR",
        help="指定输出目录（默认: api_docs）"
    )

    parser.add_argument(
        "-l", "--list",
        action="store_true",
        help="列出所有可用的模块"
    )

    args = parser.parse_args()

    # 列出可用模块
    if args.list:
        print("="*60)
        print("可用的模块列表")
        print("="*60)
        for module_name, display_name in libraries:
            try:
                importlib.import_module(module_name)
                print(f"✓ {display_name} ({module_name})")
            except ImportError:
                print(f"✗ {display_name} ({module_name}) - 未安装")
        return

    # 过滤可用的库
    available_libs = []
    for module_name, display_name in libraries:
        try:
            importlib.import_module(module_name)
            available_libs.append((module_name, display_name))
        except ImportError:
            pass

    if not available_libs:
        print("\n错误: 没有找到可用的库！")
        print("请先安装需要的库:")
        print("  pip install langchain langgraph deepagents")
        return

    # 确定要提取的库
    selected = []

    if args.all:
        selected = available_libs
    elif args.module:
        for module_name in args.module:
            found = False
            for lib_name, display_name in available_libs:
                if lib_name == module_name or lib_name.startswith(module_name):
                    selected.append((lib_name, display_name))
                    found = True
                    break
            if not found:
                print(f"⚠ 警告: 模块 '{module_name}' 未安装或不在列表中")
    else:
        # 交互式模式
        print("="*60)
        print("API 文档提取工具")
        print("="*60)

        for module_name, display_name in libraries:
            try:
                importlib.import_module(module_name)
                print(f"✓ 找到: {display_name} ({module_name})")
            except ImportError:
                print(f"✗ 未安装: {display_name} ({module_name})")

        print(f"\n共找到 {len(available_libs)} 个库")

        print("\n选择要提取的库:")
        print("  1. 全部")
        for i, (module_name, display_name) in enumerate(available_libs, 2):
            print(f"  {i}. {display_name}")

        try:
            choice = input("\n请输入选项 (默认: 1): ").strip() or "1"
            choice = int(choice)

            if choice == 1:
                selected = available_libs
            elif 2 <= choice <= len(available_libs) + 1:
                selected = [available_libs[choice - 2]]
            else:
                print("无效选项！")
                return
        except (ValueError, KeyboardInterrupt):
            print("\n\n取消操作")
            return

    if not selected:
        print("\n没有选择任何模块，退出。")
        return

    # 提取文档
    extractor = APIDocExtractor(output_dir=args.output_dir)

    for module_name, display_name in selected:
        print(f"\n处理 {display_name}...")
        extractor.visited.clear()
        extractor.extract_and_save([module_name], output_name=display_name.replace(" ", "_"))

    print("\n" + "="*60)
    print("提取完成！")
    print("="*60)
    print(f"\n文档保存在: {extractor.output_dir.absolute()}/")
    print("\n生成的文件:")
    for file in extractor.output_dir.glob("*.md"):
        print(f"  - {file.name} ({file.stat().st_size / 1024:.2f} KB)")


if __name__ == "__main__":
    main()
