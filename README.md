# API 文档

本目录包含了 LangChain、LangGraph 和 DeepAgents 等库的 API 接口文档，以 Markdown 格式提供，方便 AI 搜索查阅。

## 📚 文档列表

| 文件 | 大小 | 描述 |
|------|------|------|
| [LangChain_Core.md](./LangChain_Core.md) | 4.5 MB | LangChain 核心库文档 |
| [LangChain_OpenAI.md](./LangChain_OpenAI.md) | 1.5 MB | LangChain OpenAI 集成文档 |
| [LangGraph.md](./LangGraph.md) | 851 KB | LangGraph 库文档 |
| [LangChain.md](./LangChain.md) | 249 KB | LangChain 主库文档 |
| [DeepAgents.md](./DeepAgents.md) | 149 KB | DeepAgents 库文档 |
| [DeepAgents_CLI.md](./DeepAgents_CLI.md) | 104 KB | DeepAgents CLI 文档 |
| [LangChain_Community.md](./LangChain_Community.md) | 346 B | LangChain 社区集成文档 |

## 🔄 更新文档

要更新这些文档，请运行：

```bash
# 方式 1: 使用便捷脚本（推荐）
./extract_api_docs.sh

# 方式 2: 手动激活虚拟环境
source .venv/bin/activate
python extract_api_docs.py
```

然后选择要提取的库（输入 1 提取全部）。

## 📖 文档内容说明

每个文档包含：

- **模块信息**: 模块名称、文件路径、描述
- **类文档**:
  - 类名和继承关系
  - 类描述
  - 属性列表
  - 方法列表（包括签名、参数类型、返回类型）
- **函数文档**:
  - 函数签名
  - 参数类型提示
  - 返回类型
  - 文档字符串
- **常量列表**: 模块中定义的常量

## 💡 使用场景

这些文档可以用于：

1. **AI 辅助开发**: 将文档提供给 AI 模型，帮助理解和使用这些库
2. **快速查阅**: 离线查看 API 接口和用法
3. **代码生成**: 作为 AI 生成代码的参考资料
4. **学习研究**: 深入了解库的内部结构

## 🛠️ 工具说明

文档由 [extract_api_docs.py](../extract_api_docs.py) 工具自动生成，该工具：

- 使用 Python 的 `inspect` 模块提取运行时信息
- 递归遍历模块的子模块、类和函数
- 提取类型提示、文档字符串、源文件路径等信息
- 生成结构化的 Markdown 文档

---

**生成时间**: 2026-01-16
**工具版本**: extract_api_docs.py v1.0
