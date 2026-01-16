# DeepAgents_CLI

**生成时间**: 2026-01-16T13:53:20.880005

## 目录

1. [deepagents_cli](#deepagents-cli)

---

## 模块: `deepagents_cli`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/__init__.py`

**描述**:
DeepAgents CLI - Interactive AI coding assistant.


## 子模块
#### 模块: `deepagents_cli.agent`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/agent.py`

**描述**:
Agent management and creation for the CLI.


## 类
###### 类: `AgentMemoryMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/agent_memory.py`

**描述**:
  Middleware for loading agent-specific long-term memory.
  
  This middleware loads the agent's long-term memory from a file (agent.md)
  and injects it into the system prompt. The memory is loaded once at the
  start of the conversation and stored in state.

**特性 (Properties)**:
- `name` -   The name of the middleware instance.
  
          Defaults to the class name, but can be overridden for custom naming.

**方法**:
##### `aafter_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run after the agent execution completes.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after agent execution.
##### `aafter_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run after the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after model call.
##### `abefore_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run before the agent execution starts.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before agent execution.
##### `abefore_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run before the model is called.
  
  Args:
      state: The agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before model call.
##### `after_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run after the agent execution completes.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after agent execution.
##### `after_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run after the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after model call.
##### `awrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]) -> langchain.agents.middleware.types.ModelResponse`
  (async) Inject agent memory into the system prompt.
  
  Args:
      request: The model request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The model response from the handler.
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]', 'return': "<class 'langchain.agents.middleware.types.ModelResponse'>"}
##### `awrap_tool_call(self, request: 'ToolCallRequest', handler: 'Callable[[ToolCallRequest], Awaitable[ToolMessage | Command[Any]]]') -> 'ToolMessage | Command[Any]'`
  Intercept and control async tool execution via handler callback.
  
  The handler callback executes the tool call and returns a `ToolMessage` or
  `Command`. Middleware can call the handler multiple times for retry logic, skip
  calling it to short-circuit, or modify the request/response. Multiple middleware
  compose with first in list as outermost layer.
  
  Args:
      request: Tool call request with call `dict`, `BaseTool`, state, and runtime.
  
          Access state via `request.state` and runtime via `request.runtime`.
      handler: Async callable to execute the tool and returns `ToolMessage` or
          `Command`.
  
          Call this to execute the tool.
  
          Can be called multiple times for retry logic.
  
          Can skip calling it to short-circuit.
  
  Returns:
      `ToolMessage` or `Command` (the final result).
  
  The handler `Callable` can be invoked multiple times for retry logic.
  
  Each call to handler is independent and stateless.
  
  Examples:
      !!! example "Async retry on error"
  
          ```python
          async def awrap_tool_call(self, request, handler):
              for attempt in range(3):
                  try:
                      result = await handler(request)
                      if is_valid(result):
                          return result
                  except Exception:
                      if attempt == 2:
                          raise
              return result
          ```
  
          ```python
          async def awrap_tool_call(self, request, handler):
              if cached := await get_cache_async(request):
                  return ToolMessage(content=cached, tool_call_id=request.tool_call["id"])
              result = await handler(request)
              await save_cache_async(request, result)
              return result
          ```
##### `before_agent(self, state: deepagents_cli.agent_memory.AgentMemoryState, runtime: langgraph.runtime.Runtime) -> deepagents_cli.agent_memory.AgentMemoryStateUpdate`
  Load agent memory from file before agent execution.
  
  Loads both user agent.md and project-specific agent.md if available.
  Only loads if not already present in state.
  
  Dynamically checks for file existence on every call to catch user updates.
  
  Args:
      state: Current agent state.
      runtime: Runtime context.
  
  Returns:
      Updated state with user_memory and project_memory populated.
*类型提示*: {'state': "<class 'deepagents_cli.agent_memory.AgentMemoryState'>", 'runtime': "<class 'langgraph.runtime.Runtime'>", 'return': "<class 'deepagents_cli.agent_memory.AgentMemoryStateUpdate'>"}
##### `before_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run before the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before model call.
##### `wrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]) -> langchain.agents.middleware.types.ModelResponse`
  Inject agent memory into the system prompt.
  
  Args:
      request: The model request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The model response from the handler.
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]', 'return': "<class 'langchain.agents.middleware.types.ModelResponse'>"}
##### `wrap_tool_call(self, request: 'ToolCallRequest', handler: 'Callable[[ToolCallRequest], ToolMessage | Command[Any]]') -> 'ToolMessage | Command[Any]'`
  Intercept tool execution for retries, monitoring, or modification.
  
  Async version is `awrap_tool_call`
  
  Multiple middleware compose automatically (first defined = outermost).
  
  Exceptions propagate unless `handle_tool_errors` is configured on `ToolNode`.
  
  Args:
      request: Tool call request with call `dict`, `BaseTool`, state, and runtime.
  
          Access state via `request.state` and runtime via `request.runtime`.
      handler: `Callable` to execute the tool (can be called multiple times).
  
  Returns:
      `ToolMessage` or `Command` (the final result).
  
  The handler `Callable` can be invoked multiple times for retry logic.
  
  Each call to handler is independent and stateless.
  
  Examples:
      !!! example "Modify request before execution"
  
          ```python
          def wrap_tool_call(self, request, handler):
              modified_call = {
                  **request.tool_call,
                  "args": {
                      **request.tool_call["args"],
                      "value": request.tool_call["args"]["value"] * 2,
                  },
              }
              request = request.override(tool_call=modified_call)
              return handler(request)
          ```
  
      !!! example "Retry on error (call handler multiple times)"
  
          ```python
          def wrap_tool_call(self, request, handler):
              for attempt in range(3):
                  try:
                      result = handler(request)
                      if is_valid(result):
                          return result
                  except Exception:
                      if attempt == 2:
                          raise
              return result
          ```
  
      !!! example "Conditional retry based on response"
  
          ```python
          def wrap_tool_call(self, request, handler):
              for attempt in range(3):
                  result = handler(request)
                  if isinstance(result, ToolMessage) and result.status != "error":
                      return result
                  if attempt < 2:
                      continue
                  return result
          ```


## 函数
###### 函数: `create_cli_agent`
**签名**: `create_cli_agent(model: str | langchain_core.language_models.chat_models.BaseChatModel, assistant_id: str, *, tools: list[langchain_core.tools.base.BaseTool] | None = None, sandbox: deepagents.backends.protocol.SandboxBackendProtocol | None = None, sandbox_type: str | None = None, system_prompt: str | None = None, auto_approve: bool = False, enable_memory: bool = True, enable_skills: bool = True, enable_shell: bool = True) -> tuple[langgraph.pregel.main.Pregel, deepagents.backends.composite.CompositeBackend]`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/agent.py`

**描述**:
  Create a CLI-configured agent with flexible options.
  
  This is the main entry point for creating a deepagents CLI agent, usable both
  internally and from external code (e.g., benchmarking frameworks, Harbor).
  
  Args:
      model: LLM model to use (e.g., "anthropic:claude-sonnet-4-5-20250929")
      assistant_id: Agent identifier for memory/state storage
      tools: Additional tools to provide to agent (default: empty list)
      sandbox: Optional sandbox backend for remote execution (e.g., ModalBackend).
               If None, uses local filesystem + shell.
      sandbox_type: Type of sandbox provider ("modal", "runloop", "daytona").
                   Used for system prompt generation.
      system_prompt: Override the default system prompt. If None, generates one
                    based on sandbox_type and assistant_id.
      auto_approve: If True, automatically approves all tool calls without human
                   confirmation. Useful for automated workflows.
      enable_memory: Enable AgentMemoryMiddleware for persistent memory
      enable_skills: Enable SkillsMiddleware for custom agent skills
      enable_shell: Enable ShellMiddleware for local shell execution (only in local mode)
  
  Returns:
      2-tuple of (agent_graph, composite_backend)
      - agent_graph: Configured LangGraph Pregel instance ready for execution
      - composite_backend: CompositeBackend for file operations

**类型提示**:
- `model`: str | langchain_core.language_models.chat_models.BaseChatModel
- `assistant_id`: <class 'str'>
- `tools`: list[langchain_core.tools.base.BaseTool] | None
- `sandbox`: deepagents.backends.protocol.SandboxBackendProtocol | None
- `sandbox_type`: str | None
- `system_prompt`: str | None
- `auto_approve`: <class 'bool'>
- `enable_memory`: <class 'bool'>
- `enable_skills`: <class 'bool'>
- `enable_shell`: <class 'bool'>
- `return`: tuple[langgraph.pregel.main.Pregel, deepagents.backends.composite.CompositeBackend]

###### 函数: `get_system_prompt`
**签名**: `get_system_prompt(assistant_id: str, sandbox_type: str | None = None) -> str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/agent.py`

**描述**:
  Get the base system prompt for the agent.
  
  Args:
      assistant_id: The agent identifier for path references
      sandbox_type: Type of sandbox provider ("modal", "runloop", "daytona").
                   If None, agent is operating in local mode.
  
  Returns:
      The system prompt string (without agent.md content)

**类型提示**:
- `assistant_id`: <class 'str'>
- `sandbox_type`: str | None
- `return`: <class 'str'>

###### 函数: `list_agents`
**签名**: `list_agents() -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/agent.py`

**描述**:
List all available agents.

**类型提示**:
- `return`: <class 'NoneType'>

###### 函数: `reset_agent`
**签名**: `reset_agent(agent_name: str, source_agent: str | None = None) -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/agent.py`

**描述**:
Reset an agent to default or copy from another agent.

**类型提示**:
- `agent_name`: <class 'str'>
- `source_agent`: str | None
- `return`: <class 'NoneType'>

#### 模块: `deepagents_cli.agent_memory`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/agent_memory.py`

**描述**:
Middleware for loading agent-specific long-term memory into the system prompt.


## 类
###### 类: `AgentMemoryMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/agent_memory.py`

**描述**:
  Middleware for loading agent-specific long-term memory.
  
  This middleware loads the agent's long-term memory from a file (agent.md)
  and injects it into the system prompt. The memory is loaded once at the
  start of the conversation and stored in state.

**特性 (Properties)**:
- `name` -   The name of the middleware instance.
  
          Defaults to the class name, but can be overridden for custom naming.

**方法**:
##### `aafter_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run after the agent execution completes.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after agent execution.
##### `aafter_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run after the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after model call.
##### `abefore_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run before the agent execution starts.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before agent execution.
##### `abefore_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run before the model is called.
  
  Args:
      state: The agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before model call.
##### `after_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run after the agent execution completes.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after agent execution.
##### `after_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run after the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after model call.
##### `awrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]) -> langchain.agents.middleware.types.ModelResponse`
  (async) Inject agent memory into the system prompt.
  
  Args:
      request: The model request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The model response from the handler.
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]', 'return': "<class 'langchain.agents.middleware.types.ModelResponse'>"}
##### `awrap_tool_call(self, request: 'ToolCallRequest', handler: 'Callable[[ToolCallRequest], Awaitable[ToolMessage | Command[Any]]]') -> 'ToolMessage | Command[Any]'`
  Intercept and control async tool execution via handler callback.
  
  The handler callback executes the tool call and returns a `ToolMessage` or
  `Command`. Middleware can call the handler multiple times for retry logic, skip
  calling it to short-circuit, or modify the request/response. Multiple middleware
  compose with first in list as outermost layer.
  
  Args:
      request: Tool call request with call `dict`, `BaseTool`, state, and runtime.
  
          Access state via `request.state` and runtime via `request.runtime`.
      handler: Async callable to execute the tool and returns `ToolMessage` or
          `Command`.
  
          Call this to execute the tool.
  
          Can be called multiple times for retry logic.
  
          Can skip calling it to short-circuit.
  
  Returns:
      `ToolMessage` or `Command` (the final result).
  
  The handler `Callable` can be invoked multiple times for retry logic.
  
  Each call to handler is independent and stateless.
  
  Examples:
      !!! example "Async retry on error"
  
          ```python
          async def awrap_tool_call(self, request, handler):
              for attempt in range(3):
                  try:
                      result = await handler(request)
                      if is_valid(result):
                          return result
                  except Exception:
                      if attempt == 2:
                          raise
              return result
          ```
  
          ```python
          async def awrap_tool_call(self, request, handler):
              if cached := await get_cache_async(request):
                  return ToolMessage(content=cached, tool_call_id=request.tool_call["id"])
              result = await handler(request)
              await save_cache_async(request, result)
              return result
          ```
##### `before_agent(self, state: deepagents_cli.agent_memory.AgentMemoryState, runtime: langgraph.runtime.Runtime) -> deepagents_cli.agent_memory.AgentMemoryStateUpdate`
  Load agent memory from file before agent execution.
  
  Loads both user agent.md and project-specific agent.md if available.
  Only loads if not already present in state.
  
  Dynamically checks for file existence on every call to catch user updates.
  
  Args:
      state: Current agent state.
      runtime: Runtime context.
  
  Returns:
      Updated state with user_memory and project_memory populated.
*类型提示*: {'state': "<class 'deepagents_cli.agent_memory.AgentMemoryState'>", 'runtime': "<class 'langgraph.runtime.Runtime'>", 'return': "<class 'deepagents_cli.agent_memory.AgentMemoryStateUpdate'>"}
##### `before_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run before the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before model call.
##### `wrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]) -> langchain.agents.middleware.types.ModelResponse`
  Inject agent memory into the system prompt.
  
  Args:
      request: The model request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The model response from the handler.
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]', 'return': "<class 'langchain.agents.middleware.types.ModelResponse'>"}
##### `wrap_tool_call(self, request: 'ToolCallRequest', handler: 'Callable[[ToolCallRequest], ToolMessage | Command[Any]]') -> 'ToolMessage | Command[Any]'`
  Intercept tool execution for retries, monitoring, or modification.
  
  Async version is `awrap_tool_call`
  
  Multiple middleware compose automatically (first defined = outermost).
  
  Exceptions propagate unless `handle_tool_errors` is configured on `ToolNode`.
  
  Args:
      request: Tool call request with call `dict`, `BaseTool`, state, and runtime.
  
          Access state via `request.state` and runtime via `request.runtime`.
      handler: `Callable` to execute the tool (can be called multiple times).
  
  Returns:
      `ToolMessage` or `Command` (the final result).
  
  The handler `Callable` can be invoked multiple times for retry logic.
  
  Each call to handler is independent and stateless.
  
  Examples:
      !!! example "Modify request before execution"
  
          ```python
          def wrap_tool_call(self, request, handler):
              modified_call = {
                  **request.tool_call,
                  "args": {
                      **request.tool_call["args"],
                      "value": request.tool_call["args"]["value"] * 2,
                  },
              }
              request = request.override(tool_call=modified_call)
              return handler(request)
          ```
  
      !!! example "Retry on error (call handler multiple times)"
  
          ```python
          def wrap_tool_call(self, request, handler):
              for attempt in range(3):
                  try:
                      result = handler(request)
                      if is_valid(result):
                          return result
                  except Exception:
                      if attempt == 2:
                          raise
              return result
          ```
  
      !!! example "Conditional retry based on response"
  
          ```python
          def wrap_tool_call(self, request, handler):
              for attempt in range(3):
                  result = handler(request)
                  if isinstance(result, ToolMessage) and result.status != "error":
                      return result
                  if attempt < 2:
                      continue
                  return result
          ```

###### 类: `AgentMemoryState`(Generic, dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/agent_memory.py`

**描述**:
State for the agent memory middleware.

**属性**:
- `clear`: method_descriptor
- `copy`: method_descriptor
- `fromkeys`: builtin_function_or_method
- `get`: method_descriptor
- `items`: method_descriptor
- `keys`: method_descriptor
- `pop`: method_descriptor
- `popitem`: method_descriptor
- `setdefault`: method_descriptor
- `update`: method_descriptor
- `values`: method_descriptor

###### 类: `AgentMemoryStateUpdate`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/agent_memory.py`

**描述**:
A state update for the agent memory middleware.

**属性**:
- `clear`: method_descriptor
- `copy`: method_descriptor
- `fromkeys`: builtin_function_or_method
- `get`: method_descriptor
- `items`: method_descriptor
- `keys`: method_descriptor
- `pop`: method_descriptor
- `popitem`: method_descriptor
- `setdefault`: method_descriptor
- `update`: method_descriptor
- `values`: method_descriptor

#### 模块: `deepagents_cli.commands`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/commands.py`

**描述**:
Command handlers for slash commands and bash execution.


## 函数
###### 函数: `execute_bash_command`
**签名**: `execute_bash_command(command: str) -> bool`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/commands.py`

**描述**:
Execute a bash command and display output. Returns True if handled.

**类型提示**:
- `command`: <class 'str'>
- `return`: <class 'bool'>

###### 函数: `handle_command`
**签名**: `handle_command(command: str, agent, token_tracker: deepagents_cli.ui.TokenTracker) -> str | bool`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/commands.py`

**描述**:
Handle slash commands. Returns 'exit' to exit, True if handled, False to pass to agent.

**类型提示**:
- `command`: <class 'str'>
- `token_tracker`: <class 'deepagents_cli.ui.TokenTracker'>
- `return`: str | bool

#### 模块: `deepagents_cli.config`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/config.py`

**描述**:
Configuration, constants, and model creation for the CLI.


## 类
###### 类: `SessionState`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/config.py`

**描述**:
Holds mutable session state (auto-approve mode, etc).

**方法**:
##### `toggle_auto_approve(self) -> bool`
Toggle auto-approve and return new state.
*类型提示*: {'return': "<class 'bool'>"}

###### 类: `Settings`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/config.py`

**描述**:
  Global settings and environment detection for deepagents-cli.
  
  This class is initialized once at startup and provides access to:
  - Available models and API keys
  - Current project information
  - Tool availability (e.g., Tavily)
  - File system paths
  
  Attributes:
      project_root: Current project root directory (if in a git project)
  
      openai_api_key: OpenAI API key if available
      anthropic_api_key: Anthropic API key if available
      tavily_api_key: Tavily API key if available
      deepagents_langchain_project: LangSmith project name for deepagents agent tracing
      user_langchain_project: Original LANGSMITH_PROJECT from environment (for user code)

**属性**:
- `model_name`: NoneType
- `model_provider`: NoneType
- `project_root`: NoneType

**特性 (Properties)**:
- `has_anthropic` - Check if Anthropic API key is configured.
- `has_deepagents_langchain_project` - Check if deepagents LangChain project name is configured.
- `has_google` - Check if Google API key is configured.
- `has_openai` - Check if OpenAI API key is configured.
- `has_project` - Check if currently in a git project.
- `has_tavily` - Check if Tavily API key is configured.
- `user_deepagents_dir` -   Get the base user-level .deepagents directory.
  
          Returns:
              Path to ~/.deepagents

**方法**:
##### `ensure_agent_dir(self, agent_name: str) -> pathlib.Path`
  Ensure the global agent directory exists and return its path.
  
  Args:
      agent_name: Name of the agent
  
  Returns:
      Path to ~/.deepagents/{agent_name}
*类型提示*: {'agent_name': "<class 'str'>", 'return': "<class 'pathlib.Path'>"}
##### `ensure_project_deepagents_dir(self) -> pathlib.Path | None`
  Ensure the project .deepagents directory exists and return its path.
  
  Returns:
      Path to project .deepagents directory, or None if not in a project
*类型提示*: {'return': 'pathlib.Path | None'}
##### `ensure_project_skills_dir(self) -> pathlib.Path | None`
  Ensure project-level skills directory exists and return its path.
  
  Returns:
      Path to {project_root}/.deepagents/skills/, or None if not in a project
*类型提示*: {'return': 'pathlib.Path | None'}
##### `ensure_user_skills_dir(self, agent_name: str) -> pathlib.Path`
  Ensure user-level skills directory exists and return its path.
  
  Args:
      agent_name: Name of the agent
  
  Returns:
      Path to ~/.deepagents/{agent_name}/skills/
*类型提示*: {'agent_name': "<class 'str'>", 'return': "<class 'pathlib.Path'>"}
##### `from_environment(*, start_path: pathlib.Path | None = None) -> 'Settings'`
  Create settings by detecting the current environment.
  
  Args:
      start_path: Directory to start project detection from (defaults to cwd)
  
  Returns:
      Settings instance with detected configuration
*类型提示*: {'start_path': 'pathlib.Path | None', 'return': "<class 'deepagents_cli.config.Settings'>"}
##### `get_agent_dir(self, agent_name: str) -> pathlib.Path`
  Get the global agent directory path.
  
  Args:
      agent_name: Name of the agent
  
  Returns:
      Path to ~/.deepagents/{agent_name}
*类型提示*: {'agent_name': "<class 'str'>", 'return': "<class 'pathlib.Path'>"}
##### `get_project_agent_md_path(self) -> pathlib.Path | None`
  Get project-level agent.md path.
  
  Returns path regardless of whether the file exists.
  
  Returns:
      Path to {project_root}/.deepagents/agent.md, or None if not in a project
*类型提示*: {'return': 'pathlib.Path | None'}
##### `get_project_skills_dir(self) -> pathlib.Path | None`
  Get project-level skills directory path.
  
  Returns:
      Path to {project_root}/.deepagents/skills/, or None if not in a project
*类型提示*: {'return': 'pathlib.Path | None'}
##### `get_user_agent_md_path(self, agent_name: str) -> pathlib.Path`
  Get user-level agent.md path for a specific agent.
  
  Returns path regardless of whether the file exists.
  
  Args:
      agent_name: Name of the agent
  
  Returns:
      Path to ~/.deepagents/{agent_name}/agent.md
*类型提示*: {'agent_name': "<class 'str'>", 'return': "<class 'pathlib.Path'>"}
##### `get_user_skills_dir(self, agent_name: str) -> pathlib.Path`
  Get user-level skills directory path for a specific agent.
  
  Args:
      agent_name: Name of the agent
  
  Returns:
      Path to ~/.deepagents/{agent_name}/skills/
*类型提示*: {'agent_name': "<class 'str'>", 'return': "<class 'pathlib.Path'>"}


## 函数
###### 函数: `create_model`
**签名**: `create_model(model_name_override: str | None = None) -> langchain_core.language_models.chat_models.BaseChatModel`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/config.py`

**描述**:
  Create the appropriate model based on available API keys.
  
  Uses the global settings instance to determine which model to create.
  
  Args:
      model_name_override: Optional model name to use instead of environment variable
  
  Returns:
      ChatModel instance (OpenAI, Anthropic, or Google)
  
  Raises:
      SystemExit if no API key is configured or model provider can't be determined

**类型提示**:
- `model_name_override`: str | None
- `return`: <class 'langchain_core.language_models.chat_models.BaseChatModel'>

###### 函数: `get_default_coding_instructions`
**签名**: `get_default_coding_instructions() -> str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/config.py`

**描述**:
  Get the default coding agent instructions.
  
  These are the immutable base instructions that cannot be modified by the agent.
  Long-term memory (agent.md) is handled separately by the middleware.

**类型提示**:
- `return`: <class 'str'>


## 常量
- `settings` (Settings): Settings(openai_api_key=None, anthropic_api_key=None, google_api_key=None, tavily_api_key='tvly-XbuA...
#### 模块: `deepagents_cli.execution`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/execution.py`

**描述**:
Task execution and streaming logic for the CLI.


## 函数
###### 函数: `execute_task`
**签名**: `execute_task(user_input: str, agent, assistant_id: str | None, session_state, token_tracker: deepagents_cli.ui.TokenTracker | None = None, backend=None, image_tracker: deepagents_cli.input.ImageTracker | None = None) -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/execution.py`

**描述**:
Execute any task by passing it directly to the AI agent.

**类型提示**:
- `user_input`: <class 'str'>
- `assistant_id`: str | None
- `token_tracker`: deepagents_cli.ui.TokenTracker | None
- `image_tracker`: deepagents_cli.input.ImageTracker | None
- `return`: <class 'NoneType'>

###### 函数: `prompt_for_tool_approval`
**签名**: `prompt_for_tool_approval(action_request: langchain.agents.middleware.human_in_the_loop.ActionRequest, assistant_id: str | None) -> langchain.agents.middleware.human_in_the_loop.ApproveDecision | langchain.agents.middleware.human_in_the_loop.EditDecision | langchain.agents.middleware.human_in_the_loop.RejectDecision | dict`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/execution.py`

**描述**:
  Prompt user to approve/reject a tool action with arrow key navigation.
  
  Returns:
      Decision (ApproveDecision or RejectDecision) OR
      dict with {"type": "auto_approve_all"} to switch to auto-approve mode

**类型提示**:
- `action_request`: <class 'langchain.agents.middleware.human_in_the_loop.ActionRequest'>
- `assistant_id`: str | None
- `return`: langchain.agents.middleware.human_in_the_loop.ApproveDecision | langchain.agents.middleware.human_in_the_loop.EditDecision | langchain.agents.middleware.human_in_the_loop.RejectDecision | dict

#### 模块: `deepagents_cli.file_ops`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/file_ops.py`

**描述**:
Helpers for tracking file operations and computing diffs for CLI display.


## 类
###### 类: `ApprovalPreview`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/file_ops.py`

**描述**:
Data used to render HITL previews.

**属性**:
- `diff`: NoneType
- `diff_title`: NoneType
- `error`: NoneType

###### 类: `FileOpMetrics`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/file_ops.py`

**描述**:
Line and byte level metrics for a file operation.

**属性**:
- `bytes_written`: int
- `end_line`: NoneType
- `lines_added`: int
- `lines_read`: int
- `lines_removed`: int
- `lines_written`: int
- `start_line`: NoneType

###### 类: `FileOpTracker`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/file_ops.py`

**描述**:
Collect file operation metrics during a CLI interaction.

**方法**:
##### `complete_with_message(self, tool_message: 'Any') -> 'FileOperationRecord | None'`
*类型提示*: {'tool_message': 'typing.Any', 'return': 'deepagents_cli.file_ops.FileOperationRecord | None'}
##### `mark_hitl_approved(self, tool_name: 'str', args: 'dict[str, Any]') -> 'None'`
Mark operations matching tool_name and file_path as HIL-approved.
*类型提示*: {'tool_name': "<class 'str'>", 'args': 'dict[str, typing.Any]', 'return': "<class 'NoneType'>"}
##### `start_operation(self, tool_name: 'str', args: 'dict[str, Any]', tool_call_id: 'str | None') -> 'None'`
*类型提示*: {'tool_name': "<class 'str'>", 'args': 'dict[str, typing.Any]', 'tool_call_id': 'str | None', 'return': "<class 'NoneType'>"}
##### `update_args(self, tool_call_id: 'str', args: 'dict[str, Any]') -> 'None'`
Update arguments for an active operation and retry capturing before_content.
*类型提示*: {'tool_call_id': "<class 'str'>", 'args': 'dict[str, typing.Any]', 'return': "<class 'NoneType'>"}

###### 类: `FileOperationRecord`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/file_ops.py`

**描述**:
Track a single filesystem tool call.

**属性**:
- `after_content`: NoneType
- `before_content`: NoneType
- `diff`: NoneType
- `error`: NoneType
- `hitl_approved`: bool
- `read_output`: NoneType
- `status`: str


## 函数
###### 函数: `build_approval_preview`
**签名**: `build_approval_preview(tool_name: 'str', args: 'dict[str, Any]', assistant_id: 'str | None') -> 'ApprovalPreview | None'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/file_ops.py`

**描述**:
Collect summary info and diff for HITL approvals.

**类型提示**:
- `tool_name`: <class 'str'>
- `args`: dict[str, typing.Any]
- `assistant_id`: str | None
- `return`: deepagents_cli.file_ops.ApprovalPreview | None

###### 函数: `compute_unified_diff`
**签名**: `compute_unified_diff(before: 'str', after: 'str', display_path: 'str', *, max_lines: 'int | None' = 800, context_lines: 'int' = 3) -> 'str | None'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/file_ops.py`

**描述**:
  Compute a unified diff between before and after content.
  
  Args:
      before: Original content
      after: New content
      display_path: Path for display in diff headers
      max_lines: Maximum number of diff lines (None for unlimited)
      context_lines: Number of context lines around changes (default 3)
  
  Returns:
      Unified diff string or None if no changes

**类型提示**:
- `before`: <class 'str'>
- `after`: <class 'str'>
- `display_path`: <class 'str'>
- `max_lines`: int | None
- `context_lines`: <class 'int'>
- `return`: str | None

###### 函数: `format_display_path`
**签名**: `format_display_path(path_str: 'str | None') -> 'str'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/file_ops.py`

**描述**:
Format a path for display.

**类型提示**:
- `path_str`: str | None
- `return`: <class 'str'>

###### 函数: `resolve_physical_path`
**签名**: `resolve_physical_path(path_str: 'str | None', assistant_id: 'str | None') -> 'Path | None'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/file_ops.py`

**描述**:
Convert a virtual/relative path to a physical filesystem path.

**类型提示**:
- `path_str`: str | None
- `assistant_id`: str | None
- `return`: pathlib.Path | None

#### 模块: `deepagents_cli.image_utils`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/image_utils.py`

**描述**:
Utilities for handling image paste from clipboard.


## 类
###### 类: `ImageData`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/image_utils.py`

**描述**:
Represents a pasted image with its base64 encoding.

**方法**:
##### `to_message_content(self) -> dict`
  Convert to LangChain message content format.
  
  Returns:
      Dict with type and image_url for multimodal messages
*类型提示*: {'return': "<class 'dict'>"}


## 函数
###### 函数: `create_multimodal_content`
**签名**: `create_multimodal_content(text: str, images: list[deepagents_cli.image_utils.ImageData]) -> list[dict]`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/image_utils.py`

**描述**:
  Create multimodal message content with text and images.
  
  Args:
      text: Text content of the message
      images: List of ImageData objects
  
  Returns:
      List of content blocks in LangChain format

**类型提示**:
- `text`: <class 'str'>
- `images`: list[deepagents_cli.image_utils.ImageData]
- `return`: list[dict]

###### 函数: `encode_image_to_base64`
**签名**: `encode_image_to_base64(image_bytes: bytes) -> str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/image_utils.py`

**描述**:
  Encode image bytes to base64 string.
  
  Args:
      image_bytes: Raw image bytes
  
  Returns:
      Base64-encoded string

**类型提示**:
- `image_bytes`: <class 'bytes'>
- `return`: <class 'str'>

###### 函数: `get_clipboard_image`
**签名**: `get_clipboard_image() -> deepagents_cli.image_utils.ImageData | None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/image_utils.py`

**描述**:
  Attempt to read an image from the system clipboard.
  
  Supports macOS via `pngpaste` or `osascript`.
  
  Returns:
      ImageData if an image is found, None otherwise

**类型提示**:
- `return`: deepagents_cli.image_utils.ImageData | None

#### 模块: `deepagents_cli.input`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/input.py`

**描述**:
Input handling, completers, and prompt session for the CLI.


## 类
###### 类: `CommandCompleter`(Completer)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/input.py`

**描述**:
Activate command completion only when line starts with '/'.

**方法**:
##### `get_completions(self, document, _complete_event)`
Get command completions when / is at the start.
##### `get_completions_async(self, document: 'Document', complete_event: 'CompleteEvent') -> 'AsyncGenerator[Completion, None]'`
  Asynchronous generator for completions. (Probably, you won't have to
  override this.)
  
  Asynchronous generator of :class:`.Completion` objects.
*类型提示*: {'document': "<class 'prompt_toolkit.document.Document'>", 'complete_event': "<class 'prompt_toolkit.completion.base.CompleteEvent'>", 'return': 'typing.AsyncGenerator[prompt_toolkit.completion.base.Completion, NoneType]'}

###### 类: `FilePathCompleter`(Completer)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/input.py`

**描述**:
Activate filesystem completion only when cursor is after '@'.

**方法**:
##### `get_completions(self, document, complete_event)`
Get file path completions when @ is detected.
##### `get_completions_async(self, document: 'Document', complete_event: 'CompleteEvent') -> 'AsyncGenerator[Completion, None]'`
  Asynchronous generator for completions. (Probably, you won't have to
  override this.)
  
  Asynchronous generator of :class:`.Completion` objects.
*类型提示*: {'document': "<class 'prompt_toolkit.document.Document'>", 'complete_event': "<class 'prompt_toolkit.completion.base.CompleteEvent'>", 'return': 'typing.AsyncGenerator[prompt_toolkit.completion.base.Completion, NoneType]'}

###### 类: `ImageTracker`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/input.py`

**描述**:
Track pasted images in the current conversation.

**方法**:
##### `add_image(self, image_data: deepagents_cli.image_utils.ImageData) -> str`
  Add an image and return its placeholder text.
  
  Args:
      image_data: The image data to track
  
  Returns:
      Placeholder string like "[image 1]"
*类型提示*: {'image_data': "<class 'deepagents_cli.image_utils.ImageData'>", 'return': "<class 'str'>"}
##### `clear(self) -> None`
Clear all tracked images and reset counter.
*类型提示*: {'return': "<class 'NoneType'>"}
##### `get_images(self) -> list[deepagents_cli.image_utils.ImageData]`
Get all tracked images.
*类型提示*: {'return': 'list[deepagents_cli.image_utils.ImageData]'}


## 函数
###### 函数: `create_prompt_session`
**签名**: `create_prompt_session(_assistant_id: str, session_state: deepagents_cli.config.SessionState, image_tracker: deepagents_cli.input.ImageTracker | None = None) -> prompt_toolkit.shortcuts.prompt.PromptSession`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/input.py`

**描述**:
Create a configured PromptSession with all features.

**类型提示**:
- `_assistant_id`: <class 'str'>
- `session_state`: <class 'deepagents_cli.config.SessionState'>
- `image_tracker`: deepagents_cli.input.ImageTracker | None
- `return`: <class 'prompt_toolkit.shortcuts.prompt.PromptSession'>

###### 函数: `get_bottom_toolbar`
**签名**: `get_bottom_toolbar(session_state: deepagents_cli.config.SessionState, session_ref: dict) -> collections.abc.Callable[[], list[tuple[str, str]]]`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/input.py`

**描述**:
Return toolbar function that shows auto-approve status and BASH MODE.

**类型提示**:
- `session_state`: <class 'deepagents_cli.config.SessionState'>
- `session_ref`: <class 'dict'>
- `return`: collections.abc.Callable[[], list[tuple[str, str]]]

###### 函数: `parse_file_mentions`
**签名**: `parse_file_mentions(text: str) -> tuple[str, list[pathlib.Path]]`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/input.py`

**描述**:
Extract @file mentions and return cleaned text with resolved file paths.

**类型提示**:
- `text`: <class 'str'>
- `return`: tuple[str, list[pathlib.Path]]

###### 函数: `parse_image_placeholders`
**签名**: `parse_image_placeholders(text: str) -> tuple[str, int]`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/input.py`

**描述**:
  Count image placeholders in text.
  
  Args:
      text: Input text potentially containing [image] or [image N] placeholders
  
  Returns:
      Tuple of (text, count) where count is the number of image placeholders found

**类型提示**:
- `text`: <class 'str'>
- `return`: tuple[str, int]

#### 模块: `deepagents_cli.integrations`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/integrations/__init__.py`

**描述**:
Sandbox integrations for DeepAgents CLI.


## 子模块
###### 模块: `deepagents_cli.integrations.sandbox_factory`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/integrations/sandbox_factory.py`

**描述**:
Sandbox lifecycle management with context managers.


## 函数
######## 函数: `create_daytona_sandbox`
**签名**: `create_daytona_sandbox(*, sandbox_id: str | None = None, setup_script_path: str | None = None) -> collections.abc.Generator[deepagents.backends.protocol.SandboxBackendProtocol, None, None]`
**源文件**: `/Users/robertsong/.local/share/uv/python/cpython-3.12.11-macos-aarch64-none/lib/python3.12/contextlib.py`

**描述**:
  Create Daytona sandbox.
  
  Args:
      sandbox_id: Optional existing sandbox ID to reuse
      setup_script_path: Optional path to setup script to run after sandbox starts
  
  Yields:
      (DaytonaBackend, sandbox_id)
  
  Note:
      Connecting to existing Daytona sandbox by ID may not be supported yet.
      If sandbox_id is provided, this will raise NotImplementedError.

**类型提示**:
- `sandbox_id`: str | None
- `setup_script_path`: str | None
- `return`: collections.abc.Generator[deepagents.backends.protocol.SandboxBackendProtocol, None, None]

######## 函数: `create_modal_sandbox`
**签名**: `create_modal_sandbox(*, sandbox_id: str | None = None, setup_script_path: str | None = None) -> collections.abc.Generator[deepagents.backends.protocol.SandboxBackendProtocol, None, None]`
**源文件**: `/Users/robertsong/.local/share/uv/python/cpython-3.12.11-macos-aarch64-none/lib/python3.12/contextlib.py`

**描述**:
  Create or connect to Modal sandbox.
  
  Args:
      sandbox_id: Optional existing sandbox ID to reuse
      setup_script_path: Optional path to setup script to run after sandbox starts
  
  Yields:
      (ModalBackend, sandbox_id)
  
  Raises:
      ImportError: Modal SDK not installed
      Exception: Sandbox creation/connection failed
      FileNotFoundError: Setup script not found
      RuntimeError: Setup script failed

**类型提示**:
- `sandbox_id`: str | None
- `setup_script_path`: str | None
- `return`: collections.abc.Generator[deepagents.backends.protocol.SandboxBackendProtocol, None, None]

######## 函数: `create_runloop_sandbox`
**签名**: `create_runloop_sandbox(*, sandbox_id: str | None = None, setup_script_path: str | None = None) -> collections.abc.Generator[deepagents.backends.protocol.SandboxBackendProtocol, None, None]`
**源文件**: `/Users/robertsong/.local/share/uv/python/cpython-3.12.11-macos-aarch64-none/lib/python3.12/contextlib.py`

**描述**:
  Create or connect to Runloop devbox.
  
  Args:
      sandbox_id: Optional existing devbox ID to reuse
      setup_script_path: Optional path to setup script to run after sandbox starts
  
  Yields:
      (RunloopBackend, devbox_id)
  
  Raises:
      ImportError: Runloop SDK not installed
      ValueError: RUNLOOP_API_KEY not set
      RuntimeError: Devbox failed to start within timeout
      FileNotFoundError: Setup script not found
      RuntimeError: Setup script failed

**类型提示**:
- `sandbox_id`: str | None
- `setup_script_path`: str | None
- `return`: collections.abc.Generator[deepagents.backends.protocol.SandboxBackendProtocol, None, None]

######## 函数: `create_sandbox`
**签名**: `create_sandbox(provider: str, *, sandbox_id: str | None = None, setup_script_path: str | None = None) -> collections.abc.Generator[deepagents.backends.protocol.SandboxBackendProtocol, None, None]`
**源文件**: `/Users/robertsong/.local/share/uv/python/cpython-3.12.11-macos-aarch64-none/lib/python3.12/contextlib.py`

**描述**:
  Create or connect to a sandbox of the specified provider.
  
  This is the unified interface for sandbox creation that delegates to
  the appropriate provider-specific context manager.
  
  Args:
      provider: Sandbox provider ("modal", "runloop", "daytona")
      sandbox_id: Optional existing sandbox ID to reuse
      setup_script_path: Optional path to setup script to run after sandbox starts
  
  Yields:
      (SandboxBackend, sandbox_id)

**类型提示**:
- `provider`: <class 'str'>
- `sandbox_id`: str | None
- `setup_script_path`: str | None
- `return`: collections.abc.Generator[deepagents.backends.protocol.SandboxBackendProtocol, None, None]

######## 函数: `get_available_sandbox_types`
**签名**: `get_available_sandbox_types() -> list[str]`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/integrations/sandbox_factory.py`

**描述**:
  Get list of available sandbox provider types.
  
  Returns:
      List of sandbox type names (e.g., ["modal", "runloop", "daytona"])

**类型提示**:
- `return`: list[str]

######## 函数: `get_default_working_dir`
**签名**: `get_default_working_dir(provider: str) -> str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/integrations/sandbox_factory.py`

**描述**:
  Get the default working directory for a given sandbox provider.
  
  Args:
      provider: Sandbox provider name ("modal", "runloop", "daytona")
  
  Returns:
      Default working directory path as string
  
  Raises:
      ValueError: If provider is unknown

**类型提示**:
- `provider`: <class 'str'>
- `return`: <class 'str'>

#### 模块: `deepagents_cli.main`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/main.py`

**描述**:
Main entry point and CLI loop for deepagents.


## 函数
###### 函数: `check_cli_dependencies`
**签名**: `check_cli_dependencies() -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/main.py`

**描述**:
Check if CLI optional dependencies are installed.

**类型提示**:
- `return`: <class 'NoneType'>

###### 函数: `cli_main`
**签名**: `cli_main() -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/main.py`

**描述**:
Entry point for console script.

**类型提示**:
- `return`: <class 'NoneType'>

###### 函数: `main`
**签名**: `main(assistant_id: str, session_state, sandbox_type: str = 'none', sandbox_id: str | None = None, setup_script_path: str | None = None, model_name: str | None = None) -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/main.py`

**描述**:
  Main entry point with conditional sandbox support.
  
  Args:
      assistant_id: Agent identifier for memory storage
      session_state: Session state with auto-approve settings
      sandbox_type: Type of sandbox ("none", "modal", "runloop", "daytona")
      sandbox_id: Optional existing sandbox ID to reuse
      setup_script_path: Optional path to setup script to run in sandbox
      model_name: Optional model name to use instead of environment variable

**类型提示**:
- `assistant_id`: <class 'str'>
- `sandbox_type`: <class 'str'>
- `sandbox_id`: str | None
- `setup_script_path`: str | None
- `model_name`: str | None
- `return`: <class 'NoneType'>

###### 函数: `parse_args`
**签名**: `parse_args()`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/main.py`

**描述**:
Parse command line arguments.

###### 函数: `simple_cli`
**签名**: `simple_cli(agent, assistant_id: str | None, session_state, baseline_tokens: int = 0, backend=None, sandbox_type: str | None = None, setup_script_path: str | None = None, no_splash: bool = False) -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/main.py`

**描述**:
  Main CLI loop.
  
  Args:
      backend: Backend for file operations (CompositeBackend)
      sandbox_type: Type of sandbox being used (e.g., "modal", "runloop", "daytona").
                   If None, running in local mode.
      sandbox_id: ID of the active sandbox
      setup_script_path: Path to setup script that was run (if any)
      no_splash: If True, skip displaying the startup splash screen

**类型提示**:
- `assistant_id`: str | None
- `baseline_tokens`: <class 'int'>
- `sandbox_type`: str | None
- `setup_script_path`: str | None
- `no_splash`: <class 'bool'>
- `return`: <class 'NoneType'>

#### 模块: `deepagents_cli.shell`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/shell.py`

**描述**:
Simplified middleware that exposes a basic shell tool to agents.


## 类
###### 类: `ShellMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/shell.py`

**描述**:
  Give basic shell access to agents via the shell.
  
  This shell will execute on the local machine and has NO safeguards except
  for the human in the loop safeguard provided by the CLI itself.

**特性 (Properties)**:
- `name` -   The name of the middleware instance.
  
          Defaults to the class name, but can be overridden for custom naming.

**方法**:
##### `aafter_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run after the agent execution completes.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after agent execution.
##### `aafter_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run after the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after model call.
##### `abefore_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run before the agent execution starts.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before agent execution.
##### `abefore_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run before the model is called.
  
  Args:
      state: The agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before model call.
##### `after_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run after the agent execution completes.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after agent execution.
##### `after_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run after the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after model call.
##### `awrap_model_call(self, request: 'ModelRequest', handler: 'Callable[[ModelRequest], Awaitable[ModelResponse]]') -> 'ModelCallResult'`
  Intercept and control async model execution via handler callback.
  
  The handler callback executes the model request and returns a `ModelResponse`.
  
  Middleware can call the handler multiple times for retry logic, skip calling
  it to short-circuit, or modify the request/response. Multiple middleware
  compose with first in list as outermost layer.
  
  Args:
      request: Model request to execute (includes state and runtime).
      handler: Async callback that executes the model request and returns
          `ModelResponse`.
  
          Call this to execute the model.
  
          Can be called multiple times for retry logic.
  
          Can skip calling it to short-circuit.
  
  Returns:
      The model call result.
  
  Examples:
      !!! example "Retry on error"
  
          ```python
          async def awrap_model_call(self, request, handler):
              for attempt in range(3):
                  try:
                      return await handler(request)
                  except Exception:
                      if attempt == 2:
                          raise
          ```
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]', 'return': 'langchain.agents.middleware.types.ModelResponse | langchain_core.messages.ai.AIMessage'}
##### `awrap_tool_call(self, request: 'ToolCallRequest', handler: 'Callable[[ToolCallRequest], Awaitable[ToolMessage | Command[Any]]]') -> 'ToolMessage | Command[Any]'`
  Intercept and control async tool execution via handler callback.
  
  The handler callback executes the tool call and returns a `ToolMessage` or
  `Command`. Middleware can call the handler multiple times for retry logic, skip
  calling it to short-circuit, or modify the request/response. Multiple middleware
  compose with first in list as outermost layer.
  
  Args:
      request: Tool call request with call `dict`, `BaseTool`, state, and runtime.
  
          Access state via `request.state` and runtime via `request.runtime`.
      handler: Async callable to execute the tool and returns `ToolMessage` or
          `Command`.
  
          Call this to execute the tool.
  
          Can be called multiple times for retry logic.
  
          Can skip calling it to short-circuit.
  
  Returns:
      `ToolMessage` or `Command` (the final result).
  
  The handler `Callable` can be invoked multiple times for retry logic.
  
  Each call to handler is independent and stateless.
  
  Examples:
      !!! example "Async retry on error"
  
          ```python
          async def awrap_tool_call(self, request, handler):
              for attempt in range(3):
                  try:
                      result = await handler(request)
                      if is_valid(result):
                          return result
                  except Exception:
                      if attempt == 2:
                          raise
              return result
          ```
  
          ```python
          async def awrap_tool_call(self, request, handler):
              if cached := await get_cache_async(request):
                  return ToolMessage(content=cached, tool_call_id=request.tool_call["id"])
              result = await handler(request)
              await save_cache_async(request, result)
              return result
          ```
##### `before_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run before the agent execution starts.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before agent execution.
##### `before_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run before the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before model call.
##### `wrap_model_call(self, request: 'ModelRequest', handler: 'Callable[[ModelRequest], ModelResponse]') -> 'ModelCallResult'`
  Intercept and control model execution via handler callback.
  
  Async version is `awrap_model_call`
  
  The handler callback executes the model request and returns a `ModelResponse`.
  Middleware can call the handler multiple times for retry logic, skip calling
  it to short-circuit, or modify the request/response. Multiple middleware
  compose with first in list as outermost layer.
  
  Args:
      request: Model request to execute (includes state and runtime).
      handler: Callback that executes the model request and returns
          `ModelResponse`.
  
          Call this to execute the model.
  
          Can be called multiple times for retry logic.
  
          Can skip calling it to short-circuit.
  
  Returns:
      The model call result.
  
  Examples:
      !!! example "Retry on error"
  
          ```python
          def wrap_model_call(self, request, handler):
              for attempt in range(3):
                  try:
                      return handler(request)
                  except Exception:
                      if attempt == 2:
                          raise
          ```
  
      !!! example "Rewrite response"
  
          ```python
          def wrap_model_call(self, request, handler):
              response = handler(request)
              ai_msg = response.result[0]
              return ModelResponse(
                  result=[AIMessage(content=f"[{ai_msg.content}]")],
                  structured_response=response.structured_response,
              )
          ```
  
      !!! example "Error to fallback"
  
          ```python
          def wrap_model_call(self, request, handler):
              try:
                  return handler(request)
              except Exception:
                  return ModelResponse(result=[AIMessage(content="Service unavailable")])
          ```
  
      !!! example "Cache/short-circuit"
  
          ```python
          def wrap_model_call(self, request, handler):
              if cached := get_cache(request):
                  return cached  # Short-circuit with cached result
              response = handler(request)
              save_cache(request, response)
              return response
          ```
  
      !!! example "Simple `AIMessage` return (converted automatically)"
  
          ```python
          def wrap_model_call(self, request, handler):
              response = handler(request)
              # Can return AIMessage directly for simple cases
              return AIMessage(content="Simplified response")
          ```
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]', 'return': 'langchain.agents.middleware.types.ModelResponse | langchain_core.messages.ai.AIMessage'}
##### `wrap_tool_call(self, request: 'ToolCallRequest', handler: 'Callable[[ToolCallRequest], ToolMessage | Command[Any]]') -> 'ToolMessage | Command[Any]'`
  Intercept tool execution for retries, monitoring, or modification.
  
  Async version is `awrap_tool_call`
  
  Multiple middleware compose automatically (first defined = outermost).
  
  Exceptions propagate unless `handle_tool_errors` is configured on `ToolNode`.
  
  Args:
      request: Tool call request with call `dict`, `BaseTool`, state, and runtime.
  
          Access state via `request.state` and runtime via `request.runtime`.
      handler: `Callable` to execute the tool (can be called multiple times).
  
  Returns:
      `ToolMessage` or `Command` (the final result).
  
  The handler `Callable` can be invoked multiple times for retry logic.
  
  Each call to handler is independent and stateless.
  
  Examples:
      !!! example "Modify request before execution"
  
          ```python
          def wrap_tool_call(self, request, handler):
              modified_call = {
                  **request.tool_call,
                  "args": {
                      **request.tool_call["args"],
                      "value": request.tool_call["args"]["value"] * 2,
                  },
              }
              request = request.override(tool_call=modified_call)
              return handler(request)
          ```
  
      !!! example "Retry on error (call handler multiple times)"
  
          ```python
          def wrap_tool_call(self, request, handler):
              for attempt in range(3):
                  try:
                      result = handler(request)
                      if is_valid(result):
                          return result
                  except Exception:
                      if attempt == 2:
                          raise
              return result
          ```
  
      !!! example "Conditional retry based on response"
  
          ```python
          def wrap_tool_call(self, request, handler):
              for attempt in range(3):
                  result = handler(request)
                  if isinstance(result, ToolMessage) and result.status != "error":
                      return result
                  if attempt < 2:
                      continue
                  return result
          ```

#### 模块: `deepagents_cli.skills`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/skills/__init__.py`

**描述**:
  Skills module for deepagents CLI.
  
  Public API:
  - SkillsMiddleware: Middleware for integrating skills into agent execution
  - execute_skills_command: Execute skills subcommands (list/create/info)
  - setup_skills_parser: Setup argparse configuration for skills commands
  
  All other components are internal implementation details.


## 子模块
###### 模块: `deepagents_cli.skills.commands`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/skills/commands.py`

**描述**:
  CLI commands for skill management.
  
  These commands are registered with the CLI via cli.py:
  - deepagents skills list --agent <agent> [--project]
  - deepagents skills create <name>
  - deepagents skills info <name>


## 函数
######## 函数: `execute_skills_command`
**签名**: `execute_skills_command(args: argparse.Namespace) -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/skills/commands.py`

**描述**:
  Execute skills subcommands based on parsed arguments.
  
  Args:
      args: Parsed command line arguments with skills_command attribute

**类型提示**:
- `args`: <class 'argparse.Namespace'>
- `return`: <class 'NoneType'>

######## 函数: `setup_skills_parser`
**签名**: `setup_skills_parser(subparsers: Any) -> argparse.ArgumentParser`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/skills/commands.py`

**描述**:
Setup the skills subcommand parser with all its subcommands.

**类型提示**:
- `subparsers`: typing.Any
- `return`: <class 'argparse.ArgumentParser'>

###### 模块: `deepagents_cli.skills.load`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/skills/load.py`

**描述**:
  Skill loader for parsing and loading agent skills from SKILL.md files.
  
  This module implements Anthropic's agent skills pattern with YAML frontmatter parsing.
  Each skill is a directory containing a SKILL.md file with:
  - YAML frontmatter (name, description required)
  - Markdown instructions for the agent
  - Optional supporting files (scripts, configs, etc.)
  
  Example SKILL.md structure:
  ```markdown
  ---
  name: web-research
  description: Structured approach to conducting thorough web research
  ---
  
  # Web Research Skill
  
  ## When to Use
  - User asks you to research a topic
  ...
  ```


## 类
######## 类: `SkillMetadata`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/skills/load.py`

**描述**:
Metadata for a skill per Agent Skills spec (https://agentskills.io/specification).

**属性**:
- `clear`: method_descriptor
- `copy`: method_descriptor
- `fromkeys`: builtin_function_or_method
- `get`: method_descriptor
- `items`: method_descriptor
- `keys`: method_descriptor
- `pop`: method_descriptor
- `popitem`: method_descriptor
- `setdefault`: method_descriptor
- `update`: method_descriptor
- `values`: method_descriptor


## 函数
######## 函数: `list_skills`
**签名**: `list_skills(*, user_skills_dir: 'Path | None' = None, project_skills_dir: 'Path | None' = None) -> 'list[SkillMetadata]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/skills/load.py`

**描述**:
  List skills from user and/or project directories.
  
  When both directories are provided, project skills with the same name as
  user skills will override them.
  
  Args:
      user_skills_dir: Path to the user-level skills directory.
      project_skills_dir: Path to the project-level skills directory.
  
  Returns:
      Merged list of skill metadata from both sources, with project skills
      taking precedence over user skills when names conflict.

###### 模块: `deepagents_cli.skills.middleware`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/skills/middleware.py`

**描述**:
  Middleware for loading and exposing agent skills to the system prompt.
  
  This middleware implements Anthropic's "Agent Skills" pattern with progressive disclosure:
  1. Parse YAML frontmatter from SKILL.md files at session start
  2. Inject skills metadata (name + description) into system prompt
  3. Agent reads full SKILL.md content when relevant to a task
  
  Skills directory structure (per-agent + project):
  User-level: ~/.deepagents/{AGENT_NAME}/skills/
  Project-level: {PROJECT_ROOT}/.deepagents/skills/
  
  Example structure:
  ~/.deepagents/{AGENT_NAME}/skills/
  ├── web-research/
  │   ├── SKILL.md        # Required: YAML frontmatter + instructions
  │   └── helper.py       # Optional: supporting files
  ├── code-review/
  │   ├── SKILL.md
  │   └── checklist.md
  
  .deepagents/skills/
  ├── project-specific/
  │   └── SKILL.md        # Project-specific skills


## 类
######## 类: `SkillsMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/skills/middleware.py`

**描述**:
  Middleware for loading and exposing agent skills.
  
  This middleware implements Anthropic's agent skills pattern:
  - Loads skills metadata (name, description) from YAML frontmatter at session start
  - Injects skills list into system prompt for discoverability
  - Agent reads full SKILL.md content when a skill is relevant (progressive disclosure)
  
  Supports both user-level and project-level skills:
  - User skills: ~/.deepagents/{AGENT_NAME}/skills/
  - Project skills: {PROJECT_ROOT}/.deepagents/skills/
  - Project skills override user skills with the same name
  
  Args:
      skills_dir: Path to the user-level skills directory (per-agent).
      assistant_id: The agent identifier for path references in prompts.
      project_skills_dir: Optional path to project-level skills directory.

**特性 (Properties)**:
- `name` -   The name of the middleware instance.
  
          Defaults to the class name, but can be overridden for custom naming.

**方法**:
##### `aafter_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run after the agent execution completes.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after agent execution.
##### `aafter_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run after the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after model call.
##### `abefore_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run before the agent execution starts.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before agent execution.
##### `abefore_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run before the model is called.
  
  Args:
      state: The agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before model call.
##### `after_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run after the agent execution completes.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after agent execution.
##### `after_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run after the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after model call.
##### `awrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]) -> langchain.agents.middleware.types.ModelResponse`
  (async) Inject skills documentation into the system prompt.
  
  Args:
      request: The model request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The model response from the handler.
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]', 'return': "<class 'langchain.agents.middleware.types.ModelResponse'>"}
##### `awrap_tool_call(self, request: 'ToolCallRequest', handler: 'Callable[[ToolCallRequest], Awaitable[ToolMessage | Command[Any]]]') -> 'ToolMessage | Command[Any]'`
  Intercept and control async tool execution via handler callback.
  
  The handler callback executes the tool call and returns a `ToolMessage` or
  `Command`. Middleware can call the handler multiple times for retry logic, skip
  calling it to short-circuit, or modify the request/response. Multiple middleware
  compose with first in list as outermost layer.
  
  Args:
      request: Tool call request with call `dict`, `BaseTool`, state, and runtime.
  
          Access state via `request.state` and runtime via `request.runtime`.
      handler: Async callable to execute the tool and returns `ToolMessage` or
          `Command`.
  
          Call this to execute the tool.
  
          Can be called multiple times for retry logic.
  
          Can skip calling it to short-circuit.
  
  Returns:
      `ToolMessage` or `Command` (the final result).
  
  The handler `Callable` can be invoked multiple times for retry logic.
  
  Each call to handler is independent and stateless.
  
  Examples:
      !!! example "Async retry on error"
  
          ```python
          async def awrap_tool_call(self, request, handler):
              for attempt in range(3):
                  try:
                      result = await handler(request)
                      if is_valid(result):
                          return result
                  except Exception:
                      if attempt == 2:
                          raise
              return result
          ```
  
          ```python
          async def awrap_tool_call(self, request, handler):
              if cached := await get_cache_async(request):
                  return ToolMessage(content=cached, tool_call_id=request.tool_call["id"])
              result = await handler(request)
              await save_cache_async(request, result)
              return result
          ```
##### `before_agent(self, state: deepagents_cli.skills.middleware.SkillsState, runtime: langgraph.runtime.Runtime) -> deepagents_cli.skills.middleware.SkillsStateUpdate | None`
  Load skills metadata before agent execution.
  
  This runs once at session start to discover available skills from both
  user-level and project-level directories.
  
  Args:
      state: Current agent state.
      runtime: Runtime context.
  
  Returns:
      Updated state with skills_metadata populated.
*类型提示*: {'state': "<class 'deepagents_cli.skills.middleware.SkillsState'>", 'runtime': "<class 'langgraph.runtime.Runtime'>", 'return': 'deepagents_cli.skills.middleware.SkillsStateUpdate | None'}
##### `before_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run before the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before model call.
##### `wrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]) -> langchain.agents.middleware.types.ModelResponse`
  Inject skills documentation into the system prompt.
  
  This runs on every model call to ensure skills info is always available.
  
  Args:
      request: The model request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The model response from the handler.
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]', 'return': "<class 'langchain.agents.middleware.types.ModelResponse'>"}
##### `wrap_tool_call(self, request: 'ToolCallRequest', handler: 'Callable[[ToolCallRequest], ToolMessage | Command[Any]]') -> 'ToolMessage | Command[Any]'`
  Intercept tool execution for retries, monitoring, or modification.
  
  Async version is `awrap_tool_call`
  
  Multiple middleware compose automatically (first defined = outermost).
  
  Exceptions propagate unless `handle_tool_errors` is configured on `ToolNode`.
  
  Args:
      request: Tool call request with call `dict`, `BaseTool`, state, and runtime.
  
          Access state via `request.state` and runtime via `request.runtime`.
      handler: `Callable` to execute the tool (can be called multiple times).
  
  Returns:
      `ToolMessage` or `Command` (the final result).
  
  The handler `Callable` can be invoked multiple times for retry logic.
  
  Each call to handler is independent and stateless.
  
  Examples:
      !!! example "Modify request before execution"
  
          ```python
          def wrap_tool_call(self, request, handler):
              modified_call = {
                  **request.tool_call,
                  "args": {
                      **request.tool_call["args"],
                      "value": request.tool_call["args"]["value"] * 2,
                  },
              }
              request = request.override(tool_call=modified_call)
              return handler(request)
          ```
  
      !!! example "Retry on error (call handler multiple times)"
  
          ```python
          def wrap_tool_call(self, request, handler):
              for attempt in range(3):
                  try:
                      result = handler(request)
                      if is_valid(result):
                          return result
                  except Exception:
                      if attempt == 2:
                          raise
              return result
          ```
  
      !!! example "Conditional retry based on response"
  
          ```python
          def wrap_tool_call(self, request, handler):
              for attempt in range(3):
                  result = handler(request)
                  if isinstance(result, ToolMessage) and result.status != "error":
                      return result
                  if attempt < 2:
                      continue
                  return result
          ```

######## 类: `SkillsState`(Generic, dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/skills/middleware.py`

**描述**:
State for the skills middleware.

**属性**:
- `clear`: method_descriptor
- `copy`: method_descriptor
- `fromkeys`: builtin_function_or_method
- `get`: method_descriptor
- `items`: method_descriptor
- `keys`: method_descriptor
- `pop`: method_descriptor
- `popitem`: method_descriptor
- `setdefault`: method_descriptor
- `update`: method_descriptor
- `values`: method_descriptor

######## 类: `SkillsStateUpdate`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/skills/middleware.py`

**描述**:
State update for the skills middleware.

**属性**:
- `clear`: method_descriptor
- `copy`: method_descriptor
- `fromkeys`: builtin_function_or_method
- `get`: method_descriptor
- `items`: method_descriptor
- `keys`: method_descriptor
- `pop`: method_descriptor
- `popitem`: method_descriptor
- `setdefault`: method_descriptor
- `update`: method_descriptor
- `values`: method_descriptor


## 类
###### 类: `SkillsMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/skills/middleware.py`

**描述**:
  Middleware for loading and exposing agent skills.
  
  This middleware implements Anthropic's agent skills pattern:
  - Loads skills metadata (name, description) from YAML frontmatter at session start
  - Injects skills list into system prompt for discoverability
  - Agent reads full SKILL.md content when a skill is relevant (progressive disclosure)
  
  Supports both user-level and project-level skills:
  - User skills: ~/.deepagents/{AGENT_NAME}/skills/
  - Project skills: {PROJECT_ROOT}/.deepagents/skills/
  - Project skills override user skills with the same name
  
  Args:
      skills_dir: Path to the user-level skills directory (per-agent).
      assistant_id: The agent identifier for path references in prompts.
      project_skills_dir: Optional path to project-level skills directory.

**特性 (Properties)**:
- `name` -   The name of the middleware instance.
  
          Defaults to the class name, but can be overridden for custom naming.

**方法**:
##### `aafter_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run after the agent execution completes.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after agent execution.
##### `aafter_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run after the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after model call.
##### `abefore_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run before the agent execution starts.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before agent execution.
##### `abefore_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run before the model is called.
  
  Args:
      state: The agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before model call.
##### `after_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run after the agent execution completes.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after agent execution.
##### `after_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run after the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after model call.
##### `awrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]) -> langchain.agents.middleware.types.ModelResponse`
  (async) Inject skills documentation into the system prompt.
  
  Args:
      request: The model request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The model response from the handler.
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]', 'return': "<class 'langchain.agents.middleware.types.ModelResponse'>"}
##### `awrap_tool_call(self, request: 'ToolCallRequest', handler: 'Callable[[ToolCallRequest], Awaitable[ToolMessage | Command[Any]]]') -> 'ToolMessage | Command[Any]'`
  Intercept and control async tool execution via handler callback.
  
  The handler callback executes the tool call and returns a `ToolMessage` or
  `Command`. Middleware can call the handler multiple times for retry logic, skip
  calling it to short-circuit, or modify the request/response. Multiple middleware
  compose with first in list as outermost layer.
  
  Args:
      request: Tool call request with call `dict`, `BaseTool`, state, and runtime.
  
          Access state via `request.state` and runtime via `request.runtime`.
      handler: Async callable to execute the tool and returns `ToolMessage` or
          `Command`.
  
          Call this to execute the tool.
  
          Can be called multiple times for retry logic.
  
          Can skip calling it to short-circuit.
  
  Returns:
      `ToolMessage` or `Command` (the final result).
  
  The handler `Callable` can be invoked multiple times for retry logic.
  
  Each call to handler is independent and stateless.
  
  Examples:
      !!! example "Async retry on error"
  
          ```python
          async def awrap_tool_call(self, request, handler):
              for attempt in range(3):
                  try:
                      result = await handler(request)
                      if is_valid(result):
                          return result
                  except Exception:
                      if attempt == 2:
                          raise
              return result
          ```
  
          ```python
          async def awrap_tool_call(self, request, handler):
              if cached := await get_cache_async(request):
                  return ToolMessage(content=cached, tool_call_id=request.tool_call["id"])
              result = await handler(request)
              await save_cache_async(request, result)
              return result
          ```
##### `before_agent(self, state: deepagents_cli.skills.middleware.SkillsState, runtime: langgraph.runtime.Runtime) -> deepagents_cli.skills.middleware.SkillsStateUpdate | None`
  Load skills metadata before agent execution.
  
  This runs once at session start to discover available skills from both
  user-level and project-level directories.
  
  Args:
      state: Current agent state.
      runtime: Runtime context.
  
  Returns:
      Updated state with skills_metadata populated.
*类型提示*: {'state': "<class 'deepagents_cli.skills.middleware.SkillsState'>", 'runtime': "<class 'langgraph.runtime.Runtime'>", 'return': 'deepagents_cli.skills.middleware.SkillsStateUpdate | None'}
##### `before_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run before the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before model call.
##### `wrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]) -> langchain.agents.middleware.types.ModelResponse`
  Inject skills documentation into the system prompt.
  
  This runs on every model call to ensure skills info is always available.
  
  Args:
      request: The model request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The model response from the handler.
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]', 'return': "<class 'langchain.agents.middleware.types.ModelResponse'>"}
##### `wrap_tool_call(self, request: 'ToolCallRequest', handler: 'Callable[[ToolCallRequest], ToolMessage | Command[Any]]') -> 'ToolMessage | Command[Any]'`
  Intercept tool execution for retries, monitoring, or modification.
  
  Async version is `awrap_tool_call`
  
  Multiple middleware compose automatically (first defined = outermost).
  
  Exceptions propagate unless `handle_tool_errors` is configured on `ToolNode`.
  
  Args:
      request: Tool call request with call `dict`, `BaseTool`, state, and runtime.
  
          Access state via `request.state` and runtime via `request.runtime`.
      handler: `Callable` to execute the tool (can be called multiple times).
  
  Returns:
      `ToolMessage` or `Command` (the final result).
  
  The handler `Callable` can be invoked multiple times for retry logic.
  
  Each call to handler is independent and stateless.
  
  Examples:
      !!! example "Modify request before execution"
  
          ```python
          def wrap_tool_call(self, request, handler):
              modified_call = {
                  **request.tool_call,
                  "args": {
                      **request.tool_call["args"],
                      "value": request.tool_call["args"]["value"] * 2,
                  },
              }
              request = request.override(tool_call=modified_call)
              return handler(request)
          ```
  
      !!! example "Retry on error (call handler multiple times)"
  
          ```python
          def wrap_tool_call(self, request, handler):
              for attempt in range(3):
                  try:
                      result = handler(request)
                      if is_valid(result):
                          return result
                  except Exception:
                      if attempt == 2:
                          raise
              return result
          ```
  
      !!! example "Conditional retry based on response"
  
          ```python
          def wrap_tool_call(self, request, handler):
              for attempt in range(3):
                  result = handler(request)
                  if isinstance(result, ToolMessage) and result.status != "error":
                      return result
                  if attempt < 2:
                      continue
                  return result
          ```


## 函数
###### 函数: `execute_skills_command`
**签名**: `execute_skills_command(args: argparse.Namespace) -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/skills/commands.py`

**描述**:
  Execute skills subcommands based on parsed arguments.
  
  Args:
      args: Parsed command line arguments with skills_command attribute

**类型提示**:
- `args`: <class 'argparse.Namespace'>
- `return`: <class 'NoneType'>

###### 函数: `setup_skills_parser`
**签名**: `setup_skills_parser(subparsers: Any) -> argparse.ArgumentParser`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/skills/commands.py`

**描述**:
Setup the skills subcommand parser with all its subcommands.

**类型提示**:
- `subparsers`: typing.Any
- `return`: <class 'argparse.ArgumentParser'>

#### 模块: `deepagents_cli.tools`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/tools.py`

**描述**:
Custom tools for the CLI agent.


## 函数
###### 函数: `fetch_url`
**签名**: `fetch_url(url: str, timeout: int = 30) -> dict[str, typing.Any]`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/tools.py`

**描述**:
  Fetch content from a URL and convert HTML to markdown format.
  
  This tool fetches web page content and converts it to clean markdown text,
  making it easy to read and process HTML content. After receiving the markdown,
  you MUST synthesize the information into a natural, helpful response for the user.
  
  Args:
      url: The URL to fetch (must be a valid HTTP/HTTPS URL)
      timeout: Request timeout in seconds (default: 30)
  
  Returns:
      Dictionary containing:
      - success: Whether the request succeeded
      - url: The final URL after redirects
      - markdown_content: The page content converted to markdown
      - status_code: HTTP status code
      - content_length: Length of the markdown content in characters
  
  IMPORTANT: After using this tool:
  1. Read through the markdown content
  2. Extract relevant information that answers the user's question
  3. Synthesize this into a clear, natural language response
  4. NEVER show the raw markdown to the user unless specifically requested

**类型提示**:
- `url`: <class 'str'>
- `timeout`: <class 'int'>
- `return`: dict[str, typing.Any]

###### 函数: `http_request`
**签名**: `http_request(url: str, method: str = 'GET', headers: dict[str, str] | None = None, data: str | dict | None = None, params: dict[str, str] | None = None, timeout: int = 30) -> dict[str, typing.Any]`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/tools.py`

**描述**:
  Make HTTP requests to APIs and web services.
  
  Args:
      url: Target URL
      method: HTTP method (GET, POST, PUT, DELETE, etc.)
      headers: HTTP headers to include
      data: Request body data (string or dict)
      params: URL query parameters
      timeout: Request timeout in seconds
  
  Returns:
      Dictionary with response data including status, headers, and content

**类型提示**:
- `url`: <class 'str'>
- `method`: <class 'str'>
- `headers`: dict[str, str] | None
- `data`: str | dict | None
- `params`: dict[str, str] | None
- `timeout`: <class 'int'>
- `return`: dict[str, typing.Any]

###### 函数: `web_search`
**签名**: `web_search(query: str, max_results: int = 5, topic: Literal['general', 'news', 'finance'] = 'general', include_raw_content: bool = False)`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/tools.py`

**描述**:
  Search the web using Tavily for current information and documentation.
  
  This tool searches the web and returns relevant results. After receiving results,
  you MUST synthesize the information into a natural, helpful response for the user.
  
  Args:
      query: The search query (be specific and detailed)
      max_results: Number of results to return (default: 5)
      topic: Search topic type - "general" for most queries, "news" for current events
      include_raw_content: Include full page content (warning: uses more tokens)
  
  Returns:
      Dictionary containing:
      - results: List of search results, each with:
          - title: Page title
          - url: Page URL
          - content: Relevant excerpt from the page
          - score: Relevance score (0-1)
      - query: The original search query
  
  IMPORTANT: After using this tool:
  1. Read through the 'content' field of each result
  2. Extract relevant information that answers the user's question
  3. Synthesize this into a clear, natural language response
  4. Cite sources by mentioning the page titles or URLs
  5. NEVER show the raw JSON to the user - always provide a formatted response

**类型提示**:
- `query`: <class 'str'>
- `max_results`: <class 'int'>
- `topic`: typing.Literal['general', 'news', 'finance']
- `include_raw_content`: <class 'bool'>

#### 模块: `deepagents_cli.ui`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/ui.py`

**描述**:
UI rendering and display utilities for the CLI.


## 类
###### 类: `TokenTracker`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/ui.py`

**描述**:
Track token usage across the conversation.

**方法**:
##### `add(self, input_tokens: int, output_tokens: int) -> None`
Add tokens from a response.
*类型提示*: {'input_tokens': "<class 'int'>", 'output_tokens': "<class 'int'>", 'return': "<class 'NoneType'>"}
##### `display_last(self) -> None`
Display current context size after this turn.
*类型提示*: {'return': "<class 'NoneType'>"}
##### `display_session(self) -> None`
Display current context size.
*类型提示*: {'return': "<class 'NoneType'>"}
##### `reset(self) -> None`
Reset to baseline (for /clear command).
*类型提示*: {'return': "<class 'NoneType'>"}
##### `set_baseline(self, tokens: int) -> None`
  Set the baseline context token count.
  
  Args:
      tokens: The baseline token count (system prompt + agent.md + tools)
*类型提示*: {'tokens': "<class 'int'>", 'return': "<class 'NoneType'>"}


## 函数
###### 函数: `format_diff_rich`
**签名**: `format_diff_rich(diff_lines: list[str]) -> str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/ui.py`

**描述**:
  Format diff lines with line numbers and colors.
  
  Args:
      diff_lines: Diff lines from unified diff
  
  Returns:
      Rich-formatted diff string with line numbers

**类型提示**:
- `diff_lines`: list[str]
- `return`: <class 'str'>

###### 函数: `format_tool_display`
**签名**: `format_tool_display(tool_name: str, tool_args: dict) -> str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/ui.py`

**描述**:
  Format tool calls for display with tool-specific smart formatting.
  
  Shows the most relevant information for each tool type rather than all arguments.
  
  Args:
      tool_name: Name of the tool being called
      tool_args: Dictionary of tool arguments
  
  Returns:
      Formatted string for display (e.g., "read_file(config.py)")
  
  Examples:
      read_file(path="/long/path/file.py") → "read_file(file.py)"
      web_search(query="how to code", max_results=5) → 'web_search("how to code")'
      shell(command="pip install foo") → 'shell("pip install foo")'

**类型提示**:
- `tool_name`: <class 'str'>
- `tool_args`: <class 'dict'>
- `return`: <class 'str'>

###### 函数: `format_tool_message_content`
**签名**: `format_tool_message_content(content: Any) -> str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/ui.py`

**描述**:
Convert ToolMessage content into a printable string.

**类型提示**:
- `content`: typing.Any
- `return`: <class 'str'>

###### 函数: `render_diff`
**签名**: `render_diff(record: deepagents_cli.file_ops.FileOperationRecord) -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/ui.py`

**描述**:
Render diff for a file operation.

**类型提示**:
- `record`: <class 'deepagents_cli.file_ops.FileOperationRecord'>
- `return`: <class 'NoneType'>

###### 函数: `render_diff_block`
**签名**: `render_diff_block(diff: str, title: str) -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/ui.py`

**描述**:
Render a diff string with line numbers and colors.

**类型提示**:
- `diff`: <class 'str'>
- `title`: <class 'str'>
- `return`: <class 'NoneType'>

###### 函数: `render_file_operation`
**签名**: `render_file_operation(record: deepagents_cli.file_ops.FileOperationRecord) -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/ui.py`

**描述**:
Render a concise summary of a filesystem tool call.

**类型提示**:
- `record`: <class 'deepagents_cli.file_ops.FileOperationRecord'>
- `return`: <class 'NoneType'>

###### 函数: `render_todo_list`
**签名**: `render_todo_list(todos: list[dict]) -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/ui.py`

**描述**:
Render todo list as a rich Panel with checkboxes.

**类型提示**:
- `todos`: list[dict]
- `return`: <class 'NoneType'>

###### 函数: `show_help`
**签名**: `show_help() -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/ui.py`

**描述**:
Show help information.

**类型提示**:
- `return`: <class 'NoneType'>

###### 函数: `show_interactive_help`
**签名**: `show_interactive_help() -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/ui.py`

**描述**:
Show available commands during interactive session.

**类型提示**:
- `return`: <class 'NoneType'>

###### 函数: `truncate_value`
**签名**: `truncate_value(value: str, max_length: int = 150) -> str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/ui.py`

**描述**:
Truncate a string value if it exceeds max_length.

**类型提示**:
- `value`: <class 'str'>
- `max_length`: <class 'int'>
- `return`: <class 'str'>


## 函数
#### 函数: `cli_main`
**签名**: `cli_main() -> None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents_cli/main.py`

**描述**:
Entry point for console script.

**类型提示**:
- `return`: <class 'NoneType'>

