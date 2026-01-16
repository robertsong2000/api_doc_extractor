# LangChain

**生成时间**: 2026-01-16T13:53:19.896266

## 目录

1. [langchain](#langchain)

---

## 模块: `langchain`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/__init__.py`

**描述**:
Main entrypoint into LangChain.


## 子模块
#### 模块: `langchain.agents`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/__init__.py`

**描述**:
Entrypoint to building [Agents](https://docs.langchain.com/oss/python/langchain/agents) with LangChain.


## 子模块
###### 模块: `langchain.agents.factory`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/factory.py`

**描述**:
Agent factory for creating agents with middleware support.


## 函数
######## 函数: `create_agent`
**签名**: `create_agent(model: 'str | BaseChatModel', tools: 'Sequence[BaseTool | Callable[..., Any] | dict[str, Any]] | None' = None, *, system_prompt: 'str | SystemMessage | None' = None, middleware: 'Sequence[AgentMiddleware[StateT_co, ContextT]]' = (), response_format: 'ResponseFormat[ResponseT] | type[ResponseT] | dict[str, Any] | None' = None, state_schema: 'type[AgentState[ResponseT]] | None' = None, context_schema: 'type[ContextT] | None' = None, checkpointer: 'Checkpointer | None' = None, store: 'BaseStore | None' = None, interrupt_before: 'list[str] | None' = None, interrupt_after: 'list[str] | None' = None, debug: 'bool' = False, name: 'str | None' = None, cache: 'BaseCache[Any] | None' = None) -> 'CompiledStateGraph[AgentState[ResponseT], ContextT, _InputAgentState, _OutputAgentState[ResponseT]]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/factory.py`

**描述**:
  Creates an agent graph that calls tools in a loop until a stopping condition is met.
  
  For more details on using `create_agent`,
  visit the [Agents](https://docs.langchain.com/oss/python/langchain/agents) docs.
  
  Args:
      model: The language model for the agent.
  
          Can be a string identifier (e.g., `"openai:gpt-4"`) or a direct chat model
          instance (e.g., [`ChatOpenAI`][langchain_openai.ChatOpenAI] or other another
          [LangChain chat model](https://docs.langchain.com/oss/python/integrations/chat)).
  
          For a full list of supported model strings, see
          [`init_chat_model`][langchain.chat_models.init_chat_model(model_provider)].
  
          !!! tip ""
  
              See the [Models](https://docs.langchain.com/oss/python/langchain/models)
              docs for more information.
      tools: A list of tools, `dict`, or `Callable`.
  
          If `None` or an empty list, the agent will consist of a model node without a
          tool calling loop.
  
  
          !!! tip ""
  
              See the [Tools](https://docs.langchain.com/oss/python/langchain/tools)
              docs for more information.
      system_prompt: An optional system prompt for the LLM.
  
          Can be a `str` (which will be converted to a `SystemMessage`) or a
          `SystemMessage` instance directly. The system message is added to the
          beginning of the message list when calling the model.
      middleware: A sequence of middleware instances to apply to the agent.
  
          Middleware can intercept and modify agent behavior at various stages.
  
          !!! tip ""
  
              See the [Middleware](https://docs.langchain.com/oss/python/langchain/middleware)
              docs for more information.
      response_format: An optional configuration for structured responses.
  
          Can be a `ToolStrategy`, `ProviderStrategy`, or a Pydantic model class.
  
          If provided, the agent will handle structured output during the
          conversation flow.
  
          Raw schemas will be wrapped in an appropriate strategy based on model
          capabilities.
  
          !!! tip ""
  
              See the [Structured output](https://docs.langchain.com/oss/python/langchain/structured-output)
              docs for more information.
      state_schema: An optional `TypedDict` schema that extends `AgentState`.
  
          When provided, this schema is used instead of `AgentState` as the base
          schema for merging with middleware state schemas. This allows users to
          add custom state fields without needing to create custom middleware.
  
          Generally, it's recommended to use `state_schema` extensions via middleware
          to keep relevant extensions scoped to corresponding hooks / tools.
      context_schema: An optional schema for runtime context.
      checkpointer: An optional checkpoint saver object.
  
          Used for persisting the state of the graph (e.g., as chat memory) for a
          single thread (e.g., a single conversation).
      store: An optional store object.
  
          Used for persisting data across multiple threads (e.g., multiple
          conversations / users).
      interrupt_before: An optional list of node names to interrupt before.
  
          Useful if you want to add a user confirmation or other interrupt
          before taking an action.
      interrupt_after: An optional list of node names to interrupt after.
  
          Useful if you want to return directly or run additional processing
          on an output.
      debug: Whether to enable verbose logging for graph execution.
  
          When enabled, prints detailed information about each node execution, state
          updates, and transitions during agent runtime. Useful for debugging
          middleware behavior and understanding agent execution flow.
      name: An optional name for the `CompiledStateGraph`.
  
          This name will be automatically used when adding the agent graph to
          another graph as a subgraph node - particularly useful for building
          multi-agent systems.
      cache: An optional `BaseCache` instance to enable caching of graph execution.
  
  Returns:
      A compiled `StateGraph` that can be used for chat interactions.
  
  Raises:
      AssertionError: If duplicate middleware instances are provided.
  
  The agent node calls the language model with the messages list (after applying
  the system prompt). If the resulting [`AIMessage`][langchain.messages.AIMessage]
  contains `tool_calls`, the graph will then call the tools. The tools node executes
  the tools and adds the responses to the messages list as
  [`ToolMessage`][langchain.messages.ToolMessage] objects. The agent node then calls
  the language model again. The process repeats until no more `tool_calls` are present
  in the response. The agent then returns the full list of messages.
  
  Example:
      ```python
      from langchain.agents import create_agent
  
  
      def check_weather(location: str) -> str:
          '''Return the weather forecast for the specified location.'''
          return f"It's always sunny in {location}"
  
  
      graph = create_agent(
          model="anthropic:claude-sonnet-4-5-20250929",
          tools=[check_weather],
          system_prompt="You are a helpful assistant",
      )
      inputs = {"messages": [{"role": "user", "content": "what is the weather in sf"}]}
      for chunk in graph.stream(inputs, stream_mode="updates"):
          print(chunk)
      ```

###### 模块: `langchain.agents.middleware`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/__init__.py`

**描述**:
Entrypoint to using [middleware](https://docs.langchain.com/oss/python/langchain/middleware) plugins with [Agents](https://docs.langchain.com/oss/python/langchain/agents).


## 类
######## 类: `AgentMiddleware`(Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/types.py`

**描述**:
  Base middleware class for an agent.
  
  Subclass this and implement any of the defined methods to customize agent behavior
  between steps in the main agent loop.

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

######## 类: `AgentState`(Generic, dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/types.py`

**描述**:
State schema for the agent.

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

######## 类: `ClearToolUsesEdit`(ContextEdit)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/context_editing.py`

**描述**:
Configuration for clearing tool outputs when token limits are exceeded.

**属性**:
- `clear_at_least`: member_descriptor
- `clear_tool_inputs`: member_descriptor
- `exclude_tools`: member_descriptor
- `keep`: member_descriptor
- `placeholder`: member_descriptor
- `trigger`: member_descriptor

**方法**:
##### `apply(self, messages: 'list[AnyMessage]', *, count_tokens: 'TokenCounter') -> 'None'`
Apply the clear-tool-uses strategy.
*类型提示*: {'messages': 'list[typing.Union[langchain_core.messages.ai.AIMessage, langchain_core.messages.human.HumanMessage, langchain_core.messages.chat.ChatMessage, langchain_core.messages.system.SystemMessage, langchain_core.messages.function.FunctionMessage, langchain_core.messages.tool.ToolMessage, langchain_core.messages.ai.AIMessageChunk, langchain_core.messages.human.HumanMessageChunk, langchain_core.messages.chat.ChatMessageChunk, langchain_core.messages.system.SystemMessageChunk, langchain_core.messages.function.FunctionMessageChunk, langchain_core.messages.tool.ToolMessageChunk]]', 'count_tokens': 'collections.abc.Callable[[collections.abc.Sequence[langchain_core.messages.base.BaseMessage]], int]', 'return': "<class 'NoneType'>"}

######## 类: `CodexSandboxExecutionPolicy`(BaseExecutionPolicy)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/_execution.py`

**描述**:
  Launch the shell through the Codex CLI sandbox.
  
  Ideal when you have the Codex CLI installed and want the additional syscall and
  filesystem restrictions provided by Anthropic's Seatbelt (macOS) or Landlock/seccomp
  (Linux) profiles. Commands still run on the host, but within the sandbox requested by
  the CLI. If the Codex binary is unavailable or the runtime lacks the required
  kernel features (e.g., Landlock inside some containers), process startup fails with a
  `RuntimeError`.
  
  Configure sandbox behavior via `config_overrides` to align with your Codex CLI
  profile. This policy does not add its own resource limits; combine it with
  host-level guards (cgroups, container resource limits) as needed.

**属性**:
- `binary`: str
- `command_timeout`: float
- `max_output_bytes`: NoneType
- `max_output_lines`: int
- `platform`: str
- `startup_timeout`: float
- `termination_timeout`: float

**方法**:
##### `spawn(self, *, workspace: 'Path', env: 'Mapping[str, str]', command: 'Sequence[str]') -> 'subprocess.Popen[str]'`
Launch the persistent shell process.
*类型提示*: {'workspace': "<class 'pathlib.Path'>", 'env': 'collections.abc.Mapping[str, str]', 'command': 'collections.abc.Sequence[str]', 'return': 'subprocess.Popen[str]'}

######## 类: `ContextEditingMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/context_editing.py`

**描述**:
  Automatically prune tool results to manage context size.
  
  The middleware applies a sequence of edits when the total input token count exceeds
  configured thresholds.
  
  Currently the `ClearToolUsesEdit` strategy is supported, aligning with Anthropic's
  `clear_tool_uses_20250919` behavior [(read more)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool).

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
  Apply context edits before invoking the model via handler.
  
  Args:
      request: Model request to execute (includes state and runtime).
      handler: Async callback that executes the model request and returns
          `ModelResponse`.
  
  Returns:
      The result of invoking the handler with potentially edited messages.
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
  Apply context edits before invoking the model via handler.
  
  Args:
      request: Model request to execute (includes state and runtime).
      handler: Async callback that executes the model request and returns
          `ModelResponse`.
  
  Returns:
      The result of invoking the handler with potentially edited messages.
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

######## 类: `DockerExecutionPolicy`(BaseExecutionPolicy)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/_execution.py`

**描述**:
  Run the shell inside a dedicated Docker container.
  
  Choose this policy when commands originate from untrusted users or you require
  strong isolation between sessions. By default the workspace is bind-mounted only
  when it refers to an existing non-temporary directory; ephemeral sessions run
  without a mount to minimise host exposure. The container's network namespace is
  disabled by default (`--network none`) and you can enable further hardening via
  `read_only_rootfs` and `user`.
  
  The security guarantees depend on your Docker daemon configuration. Run the agent on
  a host where Docker is locked down (rootless mode, AppArmor/SELinux, etc.) and
  review any additional volumes or capabilities passed through ``extra_run_args``. The
  default image is `python:3.12-alpine3.19`; supply a custom image if you need
  preinstalled tooling.

**属性**:
- `binary`: str
- `command_timeout`: float
- `cpu_time_seconds`: NoneType
- `cpus`: NoneType
- `extra_run_args`: NoneType
- `image`: str
- `max_output_bytes`: NoneType
- `max_output_lines`: int
- `memory_bytes`: NoneType
- `network_enabled`: bool
- `read_only_rootfs`: bool
- `remove_container_on_exit`: bool
- `startup_timeout`: float
- `termination_timeout`: float
- `user`: NoneType

**方法**:
##### `spawn(self, *, workspace: 'Path', env: 'Mapping[str, str]', command: 'Sequence[str]') -> 'subprocess.Popen[str]'`
Launch the persistent shell process.
*类型提示*: {'workspace': "<class 'pathlib.Path'>", 'env': 'collections.abc.Mapping[str, str]', 'command': 'collections.abc.Sequence[str]', 'return': 'subprocess.Popen[str]'}

######## 类: `FilesystemFileSearchMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/file_search.py`

**描述**:
  Provides Glob and Grep search over filesystem files.
  
  This middleware adds two tools that search through local filesystem:
  
  - Glob: Fast file pattern matching by file path
  - Grep: Fast content search using ripgrep or Python fallback
  
  Example:
      ```python
      from langchain.agents import create_agent
      from langchain.agents.middleware import (
          FilesystemFileSearchMiddleware,
      )
  
      agent = create_agent(
          model=model,
          tools=[],  # Add tools as needed
          middleware=[
              FilesystemFileSearchMiddleware(root_path="/workspace"),
          ],
      )
      ```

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

######## 类: `HostExecutionPolicy`(BaseExecutionPolicy)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/_execution.py`

**描述**:
  Run the shell directly on the host process.
  
  This policy is best suited for trusted or single-tenant environments (CI jobs,
  developer workstations, pre-sandboxed containers) where the agent must access the
  host filesystem and tooling without additional isolation. Enforces optional CPU and
  memory limits to prevent runaway commands but offers **no** filesystem or network
  sandboxing; commands can modify anything the process user can reach.
  
  On Linux platforms resource limits are applied with `resource.prlimit` after the
  shell starts. On macOS, where `prlimit` is unavailable, limits are set in a
  `preexec_fn` before `exec`. In both cases the shell runs in its own process group
  so timeouts can terminate the full subtree.

**属性**:
- `command_timeout`: float
- `cpu_time_seconds`: NoneType
- `create_process_group`: bool
- `max_output_bytes`: NoneType
- `max_output_lines`: int
- `memory_bytes`: NoneType
- `startup_timeout`: float
- `termination_timeout`: float

**方法**:
##### `spawn(self, *, workspace: 'Path', env: 'Mapping[str, str]', command: 'Sequence[str]') -> 'subprocess.Popen[str]'`
Launch the persistent shell process.
*类型提示*: {'workspace': "<class 'pathlib.Path'>", 'env': 'collections.abc.Mapping[str, str]', 'command': 'collections.abc.Sequence[str]', 'return': 'subprocess.Popen[str]'}

######## 类: `HumanInTheLoopMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/human_in_the_loop.py`

**描述**:
Human in the loop middleware.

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
##### `aafter_model(self, state: langchain.agents.middleware.types.AgentState[typing.Any], runtime: langgraph.runtime.Runtime[~ContextT]) -> dict[str, typing.Any] | None`
  Async trigger interrupt flows for relevant tool calls after an `AIMessage`.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Updated message with the revised tool calls.
*类型提示*: {'state': 'langchain.agents.middleware.types.AgentState[typing.Any]', 'runtime': 'langgraph.runtime.Runtime[~ContextT]', 'return': 'dict[str, typing.Any] | None'}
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
##### `after_model(self, state: langchain.agents.middleware.types.AgentState[typing.Any], runtime: langgraph.runtime.Runtime[~ContextT]) -> dict[str, typing.Any] | None`
  Trigger interrupt flows for relevant tool calls after an `AIMessage`.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Updated message with the revised tool calls.
  
  Raises:
      ValueError: If the number of human decisions does not match the number of
          interrupted tool calls.
*类型提示*: {'state': 'langchain.agents.middleware.types.AgentState[typing.Any]', 'runtime': 'langgraph.runtime.Runtime[~ContextT]', 'return': 'dict[str, typing.Any] | None'}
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

######## 类: `InterruptOnConfig`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/human_in_the_loop.py`

**描述**:
  Configuration for an action requiring human in the loop.
  
  This is the configuration format used in the `HumanInTheLoopMiddleware.__init__`
  method.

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

######## 类: `LLMToolEmulator`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/tool_emulator.py`

**描述**:
  Emulates specified tools using an LLM instead of executing them.
  
  This middleware allows selective emulation of tools for testing purposes.
  
  By default (when `tools=None`), all tools are emulated. You can specify which
  tools to emulate by passing a list of tool names or `BaseTool` instances.
  
  Examples:
      !!! example "Emulate all tools (default behavior)"
  
          ```python
          from langchain.agents.middleware import LLMToolEmulator
  
          middleware = LLMToolEmulator()
  
          agent = create_agent(
              model="openai:gpt-4o",
              tools=[get_weather, get_user_location, calculator],
              middleware=[middleware],
          )
          ```
  
      !!! example "Emulate specific tools by name"
  
          ```python
          middleware = LLMToolEmulator(tools=["get_weather", "get_user_location"])
          ```
  
      !!! example "Use a custom model for emulation"
  
          ```python
          middleware = LLMToolEmulator(
              tools=["get_weather"], model="anthropic:claude-sonnet-4-5-20250929"
          )
          ```
  
      !!! example "Emulate specific tools by passing tool instances"
  
          ```python
          middleware = LLMToolEmulator(tools=[get_weather, get_user_location])
          ```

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
  Async version of `wrap_tool_call`.
  
  Emulate tool execution using LLM if tool should be emulated.
  
  Args:
      request: Tool call request to potentially emulate.
      handler: Async callback to execute the tool (can be called multiple times).
  
  Returns:
      ToolMessage with emulated response if tool should be emulated,
          otherwise calls handler for normal execution.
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
  Emulate tool execution using LLM if tool should be emulated.
  
  Args:
      request: Tool call request to potentially emulate.
      handler: Callback to execute the tool (can be called multiple times).
  
  Returns:
      ToolMessage with emulated response if tool should be emulated,
          otherwise calls handler for normal execution.

######## 类: `LLMToolSelectorMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/tool_selection.py`

**描述**:
  Uses an LLM to select relevant tools before calling the main model.
  
  When an agent has many tools available, this middleware filters them down
  to only the most relevant ones for the user's query. This reduces token usage
  and helps the main model focus on the right tools.
  
  Examples:
      !!! example "Limit to 3 tools"
  
          ```python
          from langchain.agents.middleware import LLMToolSelectorMiddleware
  
          middleware = LLMToolSelectorMiddleware(max_tools=3)
  
          agent = create_agent(
              model="openai:gpt-4o",
              tools=[tool1, tool2, tool3, tool4, tool5],
              middleware=[middleware],
          )
          ```
  
      !!! example "Use a smaller model for selection"
  
          ```python
          middleware = LLMToolSelectorMiddleware(model="openai:gpt-4o-mini", max_tools=2)
          ```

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
  Filter tools based on LLM selection before invoking the model via handler.
  
  Args:
      request: Model request to execute (includes state and runtime).
      handler: Async callback that executes the model request and returns
          `ModelResponse`.
  
  Returns:
      The model call result.
  
  Raises:
      AssertionError: If the selection model response is not a dict.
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
  Filter tools based on LLM selection before invoking the model via handler.
  
  Args:
      request: Model request to execute (includes state and runtime).
      handler: Async callback that executes the model request and returns
          `ModelResponse`.
  
  Returns:
      The model call result.
  
  Raises:
      AssertionError: If the selection model response is not a dict.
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

######## 类: `ModelCallLimitMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/model_call_limit.py`

**描述**:
  Tracks model call counts and enforces limits.
  
  This middleware monitors the number of model calls made during agent execution
  and can terminate the agent when specified limits are reached. It supports
  both thread-level and run-level call counting with configurable exit behaviors.
  
  Thread-level: The middleware tracks the number of model calls and persists
  call count across multiple runs (invocations) of the agent.
  
  Run-level: The middleware tracks the number of model calls made during a single
  run (invocation) of the agent.
  
  Example:
      ```python
      from langchain.agents.middleware.call_tracking import ModelCallLimitMiddleware
      from langchain.agents import create_agent
  
      # Create middleware with limits
      call_tracker = ModelCallLimitMiddleware(thread_limit=10, run_limit=5, exit_behavior="end")
  
      agent = create_agent("openai:gpt-4o", middleware=[call_tracker])
  
      # Agent will automatically jump to end when limits are exceeded
      result = await agent.invoke({"messages": [HumanMessage("Help me with a task")]})
      ```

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
##### `aafter_model(self, state: 'ModelCallLimitState', runtime: 'Runtime') -> 'dict[str, Any] | None'`
  Async increment model call counts after a model call.
  
  Args:
      state: The current agent state.
      runtime: The langgraph runtime.
  
  Returns:
      State updates with incremented call counts.
##### `abefore_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run before the agent execution starts.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before agent execution.
##### `abefore_model(self, state: 'ModelCallLimitState', runtime: 'Runtime') -> 'dict[str, Any] | None'`
  Async check model call limits before making a model call.
  
  Args:
      state: The current agent state containing call counts.
      runtime: The langgraph runtime.
  
  Returns:
      If limits are exceeded and exit_behavior is `'end'`, returns
          a `Command` to jump to the end with a limit exceeded message. Otherwise
          returns `None`.
  
  Raises:
      ModelCallLimitExceededError: If limits are exceeded and `exit_behavior`
          is `'error'`.
##### `after_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run after the agent execution completes.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after agent execution.
##### `after_model(self, state: 'ModelCallLimitState', runtime: 'Runtime') -> 'dict[str, Any] | None'`
  Increment model call counts after a model call.
  
  Args:
      state: The current agent state.
      runtime: The langgraph runtime.
  
  Returns:
      State updates with incremented call counts.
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
##### `before_model(self, state: 'ModelCallLimitState', runtime: 'Runtime') -> 'dict[str, Any] | None'`
  Check model call limits before making a model call.
  
  Args:
      state: The current agent state containing call counts.
      runtime: The langgraph runtime.
  
  Returns:
      If limits are exceeded and exit_behavior is `'end'`, returns
          a `Command` to jump to the end with a limit exceeded message. Otherwise
          returns `None`.
  
  Raises:
      ModelCallLimitExceededError: If limits are exceeded and `exit_behavior`
          is `'error'`.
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

######## 类: `ModelFallbackMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/model_fallback.py`

**描述**:
  Automatic fallback to alternative models on errors.
  
  Retries failed model calls with alternative models in sequence until
  success or all models exhausted. Primary model specified in `create_agent`.
  
  Example:
      ```python
      from langchain.agents.middleware.model_fallback import ModelFallbackMiddleware
      from langchain.agents import create_agent
  
      fallback = ModelFallbackMiddleware(
          "openai:gpt-4o-mini",  # Try first on error
          "anthropic:claude-sonnet-4-5-20250929",  # Then this
      )
  
      agent = create_agent(
          model="openai:gpt-4o",  # Primary model
          middleware=[fallback],
      )
  
      # If primary fails: tries gpt-4o-mini, then claude-sonnet-4-5-20250929
      result = await agent.invoke({"messages": [HumanMessage("Hello")]})
      ```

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
  Try fallback models in sequence on errors (async version).
  
  Args:
      request: Initial model request.
      handler: Async callback to execute the model.
  
  Returns:
      AIMessage from successful model call.
  
  Raises:
      Exception: If all models fail, re-raises last exception.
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
  Try fallback models in sequence on errors.
  
  Args:
      request: Initial model request.
      handler: Callback to execute the model.
  
  Returns:
      AIMessage from successful model call.
  
  Raises:
      Exception: If all models fail, re-raises last exception.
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

######## 类: `ModelRequest`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/types.py`

**描述**:
Model request information for the agent.

**特性 (Properties)**:
- `system_prompt` -   Get system prompt text from system_message.
  
          Returns:
              The content of the system message if present, otherwise `None`.

**方法**:
##### `override(self, **overrides: 'Unpack[_ModelRequestOverrides]') -> 'ModelRequest'`
  Replace the request with a new request with the given overrides.
  
  Returns a new `ModelRequest` instance with the specified attributes replaced.
  
  This follows an immutable pattern, leaving the original request unchanged.
  
  Args:
      **overrides: Keyword arguments for attributes to override.
  
          Supported keys:
  
          - `model`: `BaseChatModel` instance
          - `system_prompt`: deprecated, use `system_message` instead
          - `system_message`: `SystemMessage` instance
          - `messages`: `list` of messages
          - `tool_choice`: Tool choice configuration
          - `tools`: `list` of available tools
          - `response_format`: Response format specification
          - `model_settings`: Additional model settings
          - `state`: Agent state dictionary
  
  Returns:
      New `ModelRequest` instance with specified overrides applied.
  
  Examples:
      !!! example "Create a new request with different model"
  
          ```python
          new_request = request.override(model=different_model)
          ```
  
      !!! example "Override system message (preferred)"
  
          ```python
          from langchain_core.messages import SystemMessage
  
          new_request = request.override(
              system_message=SystemMessage(content="New instructions")
          )
          ```
  
      !!! example "Override multiple attributes"
  
          ```python
          new_request = request.override(
              model=ChatOpenAI(model="gpt-4o"),
              system_message=SystemMessage(content="New instructions"),
          )
          ```
  
  Raises:
      ValueError: If both `system_prompt` and `system_message` are provided.
*类型提示*: {'overrides': 'typing.Unpack[langchain.agents.middleware.types._ModelRequestOverrides]', 'return': "<class 'langchain.agents.middleware.types.ModelRequest'>"}

######## 类: `ModelResponse`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/types.py`

**描述**:
  Response from model execution including messages and optional structured output.
  
  The result will usually contain a single `AIMessage`, but may include an additional
  `ToolMessage` if the model used a tool for structured output.

**属性**:
- `structured_response`: NoneType

######## 类: `ModelRetryMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/model_retry.py`

**描述**:
  Middleware that automatically retries failed model calls with configurable backoff.
  
  Supports retrying on specific exceptions and exponential backoff.
  
  Examples:
      !!! example "Basic usage with default settings (2 retries, exponential backoff)"
  
          ```python
          from langchain.agents import create_agent
          from langchain.agents.middleware import ModelRetryMiddleware
  
          agent = create_agent(model, tools=[search_tool], middleware=[ModelRetryMiddleware()])
          ```
  
      !!! example "Retry specific exceptions only"
  
          ```python
          from anthropic import RateLimitError
          from openai import APITimeoutError
  
          retry = ModelRetryMiddleware(
              max_retries=4,
              retry_on=(APITimeoutError, RateLimitError),
              backoff_factor=1.5,
          )
          ```
  
      !!! example "Custom exception filtering"
  
          ```python
          from anthropic import APIStatusError
  
  
          def should_retry(exc: Exception) -> bool:
              # Only retry on 5xx errors
              if isinstance(exc, APIStatusError):
                  return 500 <= exc.status_code < 600
              return False
  
  
          retry = ModelRetryMiddleware(
              max_retries=3,
              retry_on=should_retry,
          )
          ```
  
      !!! example "Custom error handling"
  
          ```python
          def format_error(exc: Exception) -> str:
              return "Model temporarily unavailable. Please try again later."
  
  
          retry = ModelRetryMiddleware(
              max_retries=4,
              on_failure=format_error,
          )
          ```
  
      !!! example "Constant backoff (no exponential growth)"
  
          ```python
          retry = ModelRetryMiddleware(
              max_retries=5,
              backoff_factor=0.0,  # No exponential growth
              initial_delay=2.0,  # Always wait 2 seconds
          )
          ```
  
      !!! example "Raise exception on failure"
  
          ```python
          retry = ModelRetryMiddleware(
              max_retries=2,
              on_failure="error",  # Re-raise exception instead of returning message
          )
          ```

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
##### `awrap_model_call(self, request: 'ModelRequest', handler: 'Callable[[ModelRequest], Awaitable[ModelResponse]]') -> 'ModelResponse | AIMessage'`
  Intercept and control async model execution with retry logic.
  
  Args:
      request: Model request with model, messages, state, and runtime.
      handler: Async callable to execute the model and returns `ModelResponse`.
  
  Returns:
      `ModelResponse` or `AIMessage` (the final result).
  
  Raises:
      RuntimeError: If the retry loop completes without returning. (This should not happen.)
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
##### `wrap_model_call(self, request: 'ModelRequest', handler: 'Callable[[ModelRequest], ModelResponse]') -> 'ModelResponse | AIMessage'`
  Intercept model execution and retry on failure.
  
  Args:
      request: Model request with model, messages, state, and runtime.
      handler: Callable to execute the model (can be called multiple times).
  
  Returns:
      `ModelResponse` or `AIMessage` (the final result).
  
  Raises:
      RuntimeError: If the retry loop completes without returning. (This should not happen.)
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

######## 类: `PIIDetectionError`(Exception)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/_redaction.py`

**描述**:
Raised when configured to block on detected sensitive values.

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

######## 类: `PIIMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/pii.py`

**描述**:
  Detect and handle Personally Identifiable Information (PII) in conversations.
  
  This middleware detects common PII types and applies configurable strategies
  to handle them. It can detect emails, credit cards, IP addresses, MAC addresses, and
  URLs in both user input and agent output.
  
  Built-in PII types:
  
  - `email`: Email addresses
  - `credit_card`: Credit card numbers (validated with Luhn algorithm)
  - `ip`: IP addresses (validated with stdlib)
  - `mac_address`: MAC addresses
  - `url`: URLs (both `http`/`https` and bare URLs)
  
  Strategies:
  
  - `block`: Raise an exception when PII is detected
  - `redact`: Replace PII with `[REDACTED_TYPE]` placeholders
  - `mask`: Partially mask PII (e.g., `****-****-****-1234` for credit card)
  - `hash`: Replace PII with deterministic hash (e.g., `<email_hash:a1b2c3d4>`)
  
  Strategy Selection Guide:
  
  | Strategy | Preserves Identity? | Best For                                |
  | -------- | ------------------- | --------------------------------------- |
  | `block`  | N/A                 | Avoid PII completely                    |
  | `redact` | No                  | General compliance, log sanitization    |
  | `mask`   | No                  | Human readability, customer service UIs |
  | `hash`   | Yes (pseudonymous)  | Analytics, debugging                    |
  
  Example:
      ```python
      from langchain.agents.middleware import PIIMiddleware
      from langchain.agents import create_agent
  
      # Redact all emails in user input
      agent = create_agent(
          "openai:gpt-5",
          middleware=[
              PIIMiddleware("email", strategy="redact"),
          ],
      )
  
      # Use different strategies for different PII types
      agent = create_agent(
          "openai:gpt-4o",
          middleware=[
              PIIMiddleware("credit_card", strategy="mask"),
              PIIMiddleware("url", strategy="redact"),
              PIIMiddleware("ip", strategy="hash"),
          ],
      )
  
      # Custom PII type with regex
      agent = create_agent(
          "openai:gpt-5",
          middleware=[
              PIIMiddleware("api_key", detector=r"sk-[a-zA-Z0-9]{32}", strategy="block"),
          ],
      )
      ```

**特性 (Properties)**:
- `name` - Name of the middleware.

**方法**:
##### `aafter_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run after the agent execution completes.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after agent execution.
##### `aafter_model(self, state: 'AgentState[Any]', runtime: 'Runtime') -> 'dict[str, Any] | None'`
  Async check AI messages for PII after model invocation.
  
  Args:
      state: The current agent state.
      runtime: The langgraph runtime.
  
  Returns:
      Updated state with PII handled according to strategy, or None if no PII
          detected.
  
  Raises:
      PIIDetectionError: If PII is detected and strategy is `'block'`.
##### `abefore_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run before the agent execution starts.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before agent execution.
##### `abefore_model(self, state: 'AgentState[Any]', runtime: 'Runtime') -> 'dict[str, Any] | None'`
  Async check user messages and tool results for PII before model invocation.
  
  Args:
      state: The current agent state.
      runtime: The langgraph runtime.
  
  Returns:
      Updated state with PII handled according to strategy, or `None` if no PII
          detected.
  
  Raises:
      PIIDetectionError: If PII is detected and strategy is `'block'`.
##### `after_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Logic to run after the agent execution completes.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after agent execution.
##### `after_model(self, state: 'AgentState[Any]', runtime: 'Runtime') -> 'dict[str, Any] | None'`
  Check AI messages for PII after model invocation.
  
  Args:
      state: The current agent state.
      runtime: The langgraph runtime.
  
  Returns:
      Updated state with PII handled according to strategy, or None if no PII
          detected.
  
  Raises:
      PIIDetectionError: If PII is detected and strategy is `'block'`.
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
##### `before_model(self, state: 'AgentState[Any]', runtime: 'Runtime') -> 'dict[str, Any] | None'`
  Check user messages and tool results for PII before model invocation.
  
  Args:
      state: The current agent state.
      runtime: The langgraph runtime.
  
  Returns:
      Updated state with PII handled according to strategy, or `None` if no PII
          detected.
  
  Raises:
      PIIDetectionError: If PII is detected and strategy is `'block'`.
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

######## 类: `RedactionRule`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/_redaction.py`

**描述**:
Configuration for handling a single PII type.

**属性**:
- `detector`: NoneType
- `strategy`: str

**方法**:
##### `resolve(self) -> 'ResolvedRedactionRule'`
  Resolve runtime detector and return an immutable rule.
  
  Returns:
      The resolved redaction rule.
*类型提示*: {'return': "<class 'langchain.agents.middleware._redaction.ResolvedRedactionRule'>"}

######## 类: `ShellToolMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/shell_tool.py`

**描述**:
  Middleware that registers a persistent shell tool for agents.
  
  The middleware exposes a single long-lived shell session. Use the execution policy
  to match your deployment's security posture:
  
  * `HostExecutionPolicy` – full host access; best for trusted environments where the
      agent already runs inside a container or VM that provides isolation.
  * `CodexSandboxExecutionPolicy` – reuses the Codex CLI sandbox for additional
      syscall/filesystem restrictions when the CLI is available.
  * `DockerExecutionPolicy` – launches a separate Docker container for each agent run,
      providing harder isolation, optional read-only root filesystems, and user
      remapping.
  
  When no policy is provided the middleware defaults to `HostExecutionPolicy`.

**特性 (Properties)**:
- `name` -   The name of the middleware instance.
  
          Defaults to the class name, but can be overridden for custom naming.

**方法**:
##### `aafter_agent(self, state: 'ShellToolState', runtime: 'Runtime') -> 'None'`
Async run shutdown commands and release resources when an agent completes.
##### `aafter_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run after the model is called.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after model call.
##### `abefore_agent(self, state: 'ShellToolState', runtime: 'Runtime') -> 'dict[str, Any] | None'`
  Async start the shell session and run startup commands.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Shell session resources to be stored in the agent state.
##### `abefore_model(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run before the model is called.
  
  Args:
      state: The agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply before model call.
##### `after_agent(self, state: 'ShellToolState', runtime: 'Runtime') -> 'None'`
Run shutdown commands and release resources when an agent completes.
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
##### `before_agent(self, state: 'ShellToolState', runtime: 'Runtime') -> 'dict[str, Any] | None'`
  Start the shell session and run startup commands.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Shell session resources to be stored in the agent state.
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

######## 类: `SummarizationMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/summarization.py`

**描述**:
  Summarizes conversation history when token limits are approached.
  
  This middleware monitors message token counts and automatically summarizes older
  messages when a threshold is reached, preserving recent messages and maintaining
  context continuity by ensuring AI/Tool message pairs remain together.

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
##### `abefore_model(self, state: langchain.agents.middleware.types.AgentState[typing.Any], runtime: langgraph.runtime.Runtime) -> dict[str, typing.Any] | None`
  Process messages before model invocation, potentially triggering summarization.
  
  Args:
      state: The agent state.
      runtime: The runtime environment.
  
  Returns:
      An updated state with summarized messages if summarization was performed.
*类型提示*: {'state': 'langchain.agents.middleware.types.AgentState[typing.Any]', 'runtime': "<class 'langgraph.runtime.Runtime'>", 'return': 'dict[str, typing.Any] | None'}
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
##### `before_model(self, state: langchain.agents.middleware.types.AgentState[typing.Any], runtime: langgraph.runtime.Runtime) -> dict[str, typing.Any] | None`
  Process messages before model invocation, potentially triggering summarization.
  
  Args:
      state: The agent state.
      runtime: The runtime environment.
  
  Returns:
      An updated state with summarized messages if summarization was performed.
*类型提示*: {'state': 'langchain.agents.middleware.types.AgentState[typing.Any]', 'runtime': "<class 'langgraph.runtime.Runtime'>", 'return': 'dict[str, typing.Any] | None'}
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

######## 类: `TodoListMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/todo.py`

**描述**:
  Middleware that provides todo list management capabilities to agents.
  
  This middleware adds a `write_todos` tool that allows agents to create and manage
  structured task lists for complex multi-step operations. It's designed to help
  agents track progress, organize complex tasks, and provide users with visibility
  into task completion status.
  
  The middleware automatically injects system prompts that guide the agent on when
  and how to use the todo functionality effectively. It also enforces that the
  `write_todos` tool is called at most once per model turn, since the tool replaces
  the entire todo list and parallel calls would create ambiguity about precedence.
  
  Example:
      ```python
      from langchain.agents.middleware.todo import TodoListMiddleware
      from langchain.agents import create_agent
  
      agent = create_agent("openai:gpt-4o", middleware=[TodoListMiddleware()])
  
      # Agent now has access to write_todos tool and todo state tracking
      result = await agent.invoke({"messages": [HumanMessage("Help me refactor my codebase")]})
  
      print(result["todos"])  # Array of todo items with status tracking
      ```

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
##### `aafter_model(self, state: 'AgentState[Any]', runtime: 'Runtime') -> 'dict[str, Any] | None'`
  Check for parallel write_todos tool calls and return errors if detected.
  
  Async version of `after_model`. The todo list is designed to be updated at
  most once per model turn. Since the `write_todos` tool replaces the entire
  todo list with each call, making multiple parallel calls would create ambiguity
  about which update should take precedence. This method prevents such conflicts
  by rejecting any response that contains multiple write_todos tool calls.
  
  Args:
      state: The current agent state containing messages.
      runtime: The LangGraph runtime instance.
  
  Returns:
      A dict containing error ToolMessages for each write_todos call if multiple
      parallel calls are detected, otherwise None to allow normal execution.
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
##### `after_model(self, state: 'AgentState[Any]', runtime: 'Runtime') -> 'dict[str, Any] | None'`
  Check for parallel write_todos tool calls and return errors if detected.
  
  The todo list is designed to be updated at most once per model turn. Since
  the `write_todos` tool replaces the entire todo list with each call, making
  multiple parallel calls would create ambiguity about which update should take
  precedence. This method prevents such conflicts by rejecting any response that
  contains multiple write_todos tool calls.
  
  Args:
      state: The current agent state containing messages.
      runtime: The LangGraph runtime instance.
  
  Returns:
      A dict containing error ToolMessages for each write_todos call if multiple
      parallel calls are detected, otherwise None to allow normal execution.
##### `awrap_model_call(self, request: 'ModelRequest', handler: 'Callable[[ModelRequest], Awaitable[ModelResponse]]') -> 'ModelCallResult'`
  Update the system message to include the todo system prompt.
  
  Args:
      request: Model request to execute (includes state and runtime).
      handler: Async callback that executes the model request and returns
          `ModelResponse`.
  
  Returns:
      The model call result.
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
  Update the system message to include the todo system prompt.
  
  Args:
      request: Model request to execute (includes state and runtime).
      handler: Async callback that executes the model request and returns
          `ModelResponse`.
  
  Returns:
      The model call result.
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

######## 类: `ToolCallLimitMiddleware`(AgentMiddleware, Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/tool_call_limit.py`

**描述**:
  Track tool call counts and enforces limits during agent execution.
  
  This middleware monitors the number of tool calls made and can terminate or
  restrict execution when limits are exceeded. It supports both thread-level
  (persistent across runs) and run-level (per invocation) call counting.
  
  Configuration:
      - `exit_behavior`: How to handle when limits are exceeded
          - `'continue'`: Block exceeded tools, let execution continue (default)
          - `'error'`: Raise an exception
          - `'end'`: Stop immediately with a `ToolMessage` + AI message for the single
              tool call that exceeded the limit (raises `NotImplementedError` if there
              are other pending tool calls (due to parallel tool calling).
  
  Examples:
      !!! example "Continue execution with blocked tools (default)"
  
          ```python
          from langchain.agents.middleware.tool_call_limit import ToolCallLimitMiddleware
          from langchain.agents import create_agent
  
          # Block exceeded tools but let other tools and model continue
          limiter = ToolCallLimitMiddleware(
              thread_limit=20,
              run_limit=10,
              exit_behavior="continue",  # default
          )
  
          agent = create_agent("openai:gpt-4o", middleware=[limiter])
          ```
  
      !!! example "Stop immediately when limit exceeded"
  
          ```python
          # End execution immediately with an AI message
          limiter = ToolCallLimitMiddleware(run_limit=5, exit_behavior="end")
  
          agent = create_agent("openai:gpt-4o", middleware=[limiter])
          ```
  
      !!! example "Raise exception on limit"
  
          ```python
          # Strict limit with exception handling
          limiter = ToolCallLimitMiddleware(
              tool_name="search", thread_limit=5, exit_behavior="error"
          )
  
          agent = create_agent("openai:gpt-4o", middleware=[limiter])
  
          try:
              result = await agent.invoke({"messages": [HumanMessage("Task")]})
          except ToolCallLimitExceededError as e:
              print(f"Search limit exceeded: {e}")
          ```

**特性 (Properties)**:
- `name` -   The name of the middleware instance.
  
          Includes the tool name if specified to allow multiple instances
          of this middleware with different tool names.

**方法**:
##### `aafter_agent(self, state: 'StateT', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async logic to run after the agent execution completes.
  
  Args:
      state: The current agent state.
      runtime: The runtime context.
  
  Returns:
      Agent state updates to apply after agent execution.
##### `aafter_model(self, state: 'ToolCallLimitState[ResponseT]', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Async increment tool call counts after a model call and check limits.
  
  Args:
      state: The current agent state.
      runtime: The langgraph runtime.
  
  Returns:
      State updates with incremented tool call counts. If limits are exceeded
          and exit_behavior is `'end'`, also includes a jump to end with a
          `ToolMessage` and AI message for the single exceeded tool call.
  
  Raises:
      ToolCallLimitExceededError: If limits are exceeded and `exit_behavior`
          is `'error'`.
      NotImplementedError: If limits are exceeded, `exit_behavior` is `'end'`,
          and there are multiple tool calls.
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
##### `after_model(self, state: 'ToolCallLimitState[ResponseT]', runtime: 'Runtime[ContextT]') -> 'dict[str, Any] | None'`
  Increment tool call counts after a model call and check limits.
  
  Args:
      state: The current agent state.
      runtime: The langgraph runtime.
  
  Returns:
      State updates with incremented tool call counts. If limits are exceeded
          and exit_behavior is `'end'`, also includes a jump to end with a
          `ToolMessage` and AI message for the single exceeded tool call.
  
  Raises:
      ToolCallLimitExceededError: If limits are exceeded and `exit_behavior`
          is `'error'`.
      NotImplementedError: If limits are exceeded, `exit_behavior` is `'end'`,
          and there are multiple tool calls.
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

######## 类: `ToolRetryMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/tool_retry.py`

**描述**:
  Middleware that automatically retries failed tool calls with configurable backoff.
  
  Supports retrying on specific exceptions and exponential backoff.
  
  Examples:
      !!! example "Basic usage with default settings (2 retries, exponential backoff)"
  
          ```python
          from langchain.agents import create_agent
          from langchain.agents.middleware import ToolRetryMiddleware
  
          agent = create_agent(model, tools=[search_tool], middleware=[ToolRetryMiddleware()])
          ```
  
      !!! example "Retry specific exceptions only"
  
          ```python
          from requests.exceptions import RequestException, Timeout
  
          retry = ToolRetryMiddleware(
              max_retries=4,
              retry_on=(RequestException, Timeout),
              backoff_factor=1.5,
          )
          ```
  
      !!! example "Custom exception filtering"
  
          ```python
          from requests.exceptions import HTTPError
  
  
          def should_retry(exc: Exception) -> bool:
              # Only retry on 5xx errors
              if isinstance(exc, HTTPError):
                  return 500 <= exc.status_code < 600
              return False
  
  
          retry = ToolRetryMiddleware(
              max_retries=3,
              retry_on=should_retry,
          )
          ```
  
      !!! example "Apply to specific tools with custom error handling"
  
          ```python
          def format_error(exc: Exception) -> str:
              return "Database temporarily unavailable. Please try again later."
  
  
          retry = ToolRetryMiddleware(
              max_retries=4,
              tools=["search_database"],
              on_failure=format_error,
          )
          ```
  
      !!! example "Apply to specific tools using `BaseTool` instances"
  
          ```python
          from langchain_core.tools import tool
  
  
          @tool
          def search_database(query: str) -> str:
              '''Search the database.'''
              return results
  
  
          retry = ToolRetryMiddleware(
              max_retries=4,
              tools=[search_database],  # Pass BaseTool instance
          )
          ```
  
      !!! example "Constant backoff (no exponential growth)"
  
          ```python
          retry = ToolRetryMiddleware(
              max_retries=5,
              backoff_factor=0.0,  # No exponential growth
              initial_delay=2.0,  # Always wait 2 seconds
          )
          ```
  
      !!! example "Raise exception on failure"
  
          ```python
          retry = ToolRetryMiddleware(
              max_retries=2,
              on_failure="error",  # Re-raise exception instead of returning message
          )
          ```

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
  Intercept and control async tool execution with retry logic.
  
  Args:
      request: Tool call request with call `dict`, `BaseTool`, state, and runtime.
      handler: Async callable to execute the tool and returns `ToolMessage` or
          `Command`.
  
  Returns:
      `ToolMessage` or `Command` (the final result).
  
  Raises:
      RuntimeError: If the retry loop completes without returning. This should not happen.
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
  Intercept tool execution and retry on failure.
  
  Args:
      request: Tool call request with call dict, `BaseTool`, state, and runtime.
      handler: Callable to execute the tool (can be called multiple times).
  
  Returns:
      `ToolMessage` or `Command` (the final result).
  
  Raises:
      RuntimeError: If the retry loop completes without returning. This should not happen.


## 函数
######## 函数: `after_agent`
**签名**: `after_agent(func: '_CallableWithStateAndRuntime[StateT, ContextT] | None' = None, *, state_schema: 'type[StateT] | None' = None, tools: 'list[BaseTool] | None' = None, can_jump_to: 'list[JumpTo] | None' = None, name: 'str | None' = None) -> 'Callable[[_CallableWithStateAndRuntime[StateT, ContextT]], AgentMiddleware[StateT, ContextT]] | AgentMiddleware[StateT, ContextT]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/types.py`

**描述**:
  Decorator used to dynamically create a middleware with the `after_agent` hook.
  
  Async version is `aafter_agent`.
  
  Args:
      func: The function to be decorated.
  
          Must accept: `state: StateT, runtime: Runtime[ContextT]` - State and runtime
          context
      state_schema: Optional custom state schema type.
  
          If not provided, uses the default `AgentState` schema.
      tools: Optional list of additional tools to register with this middleware.
      can_jump_to: Optional list of valid jump destinations for conditional edges.
  
          Valid values are: `'tools'`, `'model'`, `'end'`
      name: Optional name for the generated middleware class.
  
          If not provided, uses the decorated function's name.
  
  Returns:
      Either an `AgentMiddleware` instance (if func is provided) or a decorator
          function that can be applied to a function.
  
  The decorated function should return:
  
  - `dict[str, Any]` - State updates to merge into the agent state
  - `Command` - A command to control flow (e.g., jump to different node)
  - `None` - No state updates or flow control
  
  Examples:
      !!! example "Basic usage for logging agent completion"
  
          ```python
          @after_agent
          def log_completion(state: AgentState, runtime: Runtime) -> None:
              print(f"Agent completed with {len(state['messages'])} messages")
          ```
  
      !!! example "With custom state schema"
  
          ```python
          @after_agent(state_schema=MyCustomState, name="MyAfterAgentMiddleware")
          def custom_after_agent(state: MyCustomState, runtime: Runtime) -> dict[str, Any]:
              return {"custom_field": "finalized_value"}
          ```
  
      !!! example "Streaming custom events on completion"
  
          Use `runtime.stream_writer` to emit custom events when agent completes.
          Events are received when streaming with `stream_mode="custom"`.
  
          ```python
          @after_agent
          async def notify_completion(state: AgentState, runtime: Runtime) -> None:
              '''Notify user that agent has completed.'''
              runtime.stream_writer(
                  {
                      "type": "status",
                      "message": "Agent execution complete!",
                      "total_messages": len(state["messages"]),
                  }
              )
          ```

######## 函数: `after_model`
**签名**: `after_model(func: '_CallableWithStateAndRuntime[StateT, ContextT] | None' = None, *, state_schema: 'type[StateT] | None' = None, tools: 'list[BaseTool] | None' = None, can_jump_to: 'list[JumpTo] | None' = None, name: 'str | None' = None) -> 'Callable[[_CallableWithStateAndRuntime[StateT, ContextT]], AgentMiddleware[StateT, ContextT]] | AgentMiddleware[StateT, ContextT]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/types.py`

**描述**:
  Decorator used to dynamically create a middleware with the `after_model` hook.
  
  Args:
      func: The function to be decorated.
  
          Must accept: `state: StateT, runtime: Runtime[ContextT]` - State and runtime
          context
      state_schema: Optional custom state schema type.
  
          If not provided, uses the default `AgentState` schema.
      tools: Optional list of additional tools to register with this middleware.
      can_jump_to: Optional list of valid jump destinations for conditional edges.
  
          Valid values are: `'tools'`, `'model'`, `'end'`
      name: Optional name for the generated middleware class.
  
          If not provided, uses the decorated function's name.
  
  Returns:
      Either an `AgentMiddleware` instance (if func is provided) or a decorator
          function that can be applied to a function.
  
  The decorated function should return:
  
  - `dict[str, Any]` - State updates to merge into the agent state
  - `Command` - A command to control flow (e.g., jump to different node)
  - `None` - No state updates or flow control
  
  Examples:
      !!! example "Basic usage for logging model responses"
  
          ```python
          @after_model
          def log_latest_message(state: AgentState, runtime: Runtime) -> None:
              print(state["messages"][-1].content)
          ```
  
      !!! example "With custom state schema"
  
          ```python
          @after_model(state_schema=MyCustomState, name="MyAfterModelMiddleware")
          def custom_after_model(state: MyCustomState, runtime: Runtime) -> dict[str, Any]:
              return {"custom_field": "updated_after_model"}
          ```
  
      !!! example "Streaming custom events after model call"
  
          Use `runtime.stream_writer` to emit custom events after model responds.
          Events are received when streaming with `stream_mode="custom"`.
  
          ```python
          @after_model
          async def notify_model_response(state: AgentState, runtime: Runtime) -> None:
              '''Notify user after model has responded.'''
              last_message = state["messages"][-1]
              has_tool_calls = hasattr(last_message, "tool_calls") and last_message.tool_calls
              runtime.stream_writer(
                  {
                      "type": "status",
                      "message": "Using tools..." if has_tool_calls else "Response ready!",
                  }
              )
          ```

######## 函数: `before_agent`
**签名**: `before_agent(func: '_CallableWithStateAndRuntime[StateT, ContextT] | None' = None, *, state_schema: 'type[StateT] | None' = None, tools: 'list[BaseTool] | None' = None, can_jump_to: 'list[JumpTo] | None' = None, name: 'str | None' = None) -> 'Callable[[_CallableWithStateAndRuntime[StateT, ContextT]], AgentMiddleware[StateT, ContextT]] | AgentMiddleware[StateT, ContextT]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/types.py`

**描述**:
  Decorator used to dynamically create a middleware with the `before_agent` hook.
  
  Args:
      func: The function to be decorated.
  
          Must accept: `state: StateT, runtime: Runtime[ContextT]` - State and runtime
          context
      state_schema: Optional custom state schema type.
  
          If not provided, uses the default `AgentState` schema.
      tools: Optional list of additional tools to register with this middleware.
      can_jump_to: Optional list of valid jump destinations for conditional edges.
  
          Valid values are: `'tools'`, `'model'`, `'end'`
      name: Optional name for the generated middleware class.
  
          If not provided, uses the decorated function's name.
  
  Returns:
      Either an `AgentMiddleware` instance (if func is provided directly) or a
          decorator function that can be applied to a function it is wrapping.
  
  The decorated function should return:
  
  - `dict[str, Any]` - State updates to merge into the agent state
  - `Command` - A command to control flow (e.g., jump to different node)
  - `None` - No state updates or flow control
  
  Examples:
      !!! example "Basic usage"
  
          ```python
          @before_agent
          def log_before_agent(state: AgentState, runtime: Runtime) -> None:
              print(f"Starting agent with {len(state['messages'])} messages")
          ```
  
      !!! example "With conditional jumping"
  
          ```python
          @before_agent(can_jump_to=["end"])
          def conditional_before_agent(
              state: AgentState, runtime: Runtime
          ) -> dict[str, Any] | None:
              if some_condition(state):
                  return {"jump_to": "end"}
              return None
          ```
  
      !!! example "With custom state schema"
  
          ```python
          @before_agent(state_schema=MyCustomState)
          def custom_before_agent(state: MyCustomState, runtime: Runtime) -> dict[str, Any]:
              return {"custom_field": "initialized_value"}
          ```
  
      !!! example "Streaming custom events"
  
          Use `runtime.stream_writer` to emit custom events during agent execution.
          Events are received when streaming with `stream_mode="custom"`.
  
          ```python
          from langchain.agents import create_agent
          from langchain.agents.middleware import before_agent, AgentState
          from langchain.messages import HumanMessage
          from langgraph.runtime import Runtime
  
  
          @before_agent
          async def notify_start(state: AgentState, runtime: Runtime) -> None:
              '''Notify user that agent is starting.'''
              runtime.stream_writer(
                  {
                      "type": "status",
                      "message": "Initializing agent session...",
                  }
              )
              # Perform prerequisite tasks here
              runtime.stream_writer({"type": "status", "message": "Agent ready!"})
  
  
          agent = create_agent(
              model="openai:gpt-5.2",
              tools=[...],
              middleware=[notify_start],
          )
  
          # Consume with stream_mode="custom" to receive events
          async for mode, event in agent.astream(
              {"messages": [HumanMessage("Hello")]},
              stream_mode=["updates", "custom"],
          ):
              if mode == "custom":
                  print(f"Status: {event}")
          ```

######## 函数: `before_model`
**签名**: `before_model(func: '_CallableWithStateAndRuntime[StateT, ContextT] | None' = None, *, state_schema: 'type[StateT] | None' = None, tools: 'list[BaseTool] | None' = None, can_jump_to: 'list[JumpTo] | None' = None, name: 'str | None' = None) -> 'Callable[[_CallableWithStateAndRuntime[StateT, ContextT]], AgentMiddleware[StateT, ContextT]] | AgentMiddleware[StateT, ContextT]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/types.py`

**描述**:
  Decorator used to dynamically create a middleware with the `before_model` hook.
  
  Args:
      func: The function to be decorated.
  
          Must accept: `state: StateT, runtime: Runtime[ContextT]` - State and runtime
              context
      state_schema: Optional custom state schema type.
  
          If not provided, uses the default `AgentState` schema.
      tools: Optional list of additional tools to register with this middleware.
      can_jump_to: Optional list of valid jump destinations for conditional edges.
  
          Valid values are: `'tools'`, `'model'`, `'end'`
      name: Optional name for the generated middleware class.
  
          If not provided, uses the decorated function's name.
  
  Returns:
      Either an `AgentMiddleware` instance (if func is provided directly) or a
          decorator function that can be applied to a function it is wrapping.
  
  The decorated function should return:
  
  - `dict[str, Any]` - State updates to merge into the agent state
  - `Command` - A command to control flow (e.g., jump to different node)
  - `None` - No state updates or flow control
  
  Examples:
      !!! example "Basic usage"
  
          ```python
          @before_model
          def log_before_model(state: AgentState, runtime: Runtime) -> None:
              print(f"About to call model with {len(state['messages'])} messages")
          ```
  
      !!! example "With conditional jumping"
  
          ```python
          @before_model(can_jump_to=["end"])
          def conditional_before_model(
              state: AgentState, runtime: Runtime
          ) -> dict[str, Any] | None:
              if some_condition(state):
                  return {"jump_to": "end"}
              return None
          ```
  
      !!! example "With custom state schema"
  
          ```python
          @before_model(state_schema=MyCustomState)
          def custom_before_model(state: MyCustomState, runtime: Runtime) -> dict[str, Any]:
              return {"custom_field": "updated_value"}
          ```
  
      !!! example "Streaming custom events before model call"
  
          Use `runtime.stream_writer` to emit custom events before each model invocation.
          Events are received when streaming with `stream_mode="custom"`.
  
          ```python
          @before_model
          async def notify_model_call(state: AgentState, runtime: Runtime) -> None:
              '''Notify user before model is called.'''
              runtime.stream_writer(
                  {
                      "type": "status",
                      "message": "Thinking...",
                  }
              )
          ```

######## 函数: `dynamic_prompt`
**签名**: `dynamic_prompt(func: '_CallableReturningSystemMessage[StateT, ContextT] | None' = None) -> 'Callable[[_CallableReturningSystemMessage[StateT, ContextT]], AgentMiddleware[StateT, ContextT]] | AgentMiddleware[StateT, ContextT]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/types.py`

**描述**:
  Decorator used to dynamically generate system prompts for the model.
  
  This is a convenience decorator that creates middleware using `wrap_model_call`
  specifically for dynamic prompt generation. The decorated function should return
  a string that will be set as the system prompt for the model request.
  
  Args:
      func: The function to be decorated.
  
          Must accept: `request: ModelRequest` - Model request (contains state and
          runtime)
  
  Returns:
      Either an `AgentMiddleware` instance (if func is provided) or a decorator
          function that can be applied to a function.
  
  The decorated function should return:
      - `str` – The system prompt string to use for the model request
      - `SystemMessage` – A complete system message to use for the model request
  
  Examples:
      Basic usage with dynamic content:
  
      ```python
      @dynamic_prompt
      def my_prompt(request: ModelRequest) -> str:
          user_name = request.runtime.context.get("user_name", "User")
          return f"You are a helpful assistant helping {user_name}."
      ```
  
      Using state to customize the prompt:
  
      ```python
      @dynamic_prompt
      def context_aware_prompt(request: ModelRequest) -> str:
          msg_count = len(request.state["messages"])
          if msg_count > 10:
              return "You are in a long conversation. Be concise."
          return "You are a helpful assistant."
      ```
  
      Using with agent:
  
      ```python
      agent = create_agent(model, middleware=[my_prompt])
      ```

**类型提示**:
- `func`: typing.Optional[langchain.agents.middleware.types._CallableReturningSystemMessage[~StateT, ~ContextT]]
- `return`: typing.Union[collections.abc.Callable[[langchain.agents.middleware.types._CallableReturningSystemMessage[~StateT, ~ContextT]], langchain.agents.middleware.types.AgentMiddleware[~StateT, ~ContextT]], langchain.agents.middleware.types.AgentMiddleware[~StateT, ~ContextT]]

######## 函数: `hook_config`
**签名**: `hook_config(*, can_jump_to: 'list[JumpTo] | None' = None) -> 'Callable[[CallableT], CallableT]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/types.py`

**描述**:
  Decorator to configure hook behavior in middleware methods.
  
  Use this decorator on `before_model` or `after_model` methods in middleware classes
  to configure their behavior. Currently supports specifying which destinations they
  can jump to, which establishes conditional edges in the agent graph.
  
  Args:
      can_jump_to: Optional list of valid jump destinations.
  
          Can be:
  
          - `'tools'`: Jump to the tools node
          - `'model'`: Jump back to the model node
          - `'end'`: Jump to the end of the graph
  
  Returns:
      Decorator function that marks the method with configuration metadata.
  
  Examples:
      !!! example "Using decorator on a class method"
  
          ```python
          class MyMiddleware(AgentMiddleware):
              @hook_config(can_jump_to=["end", "model"])
              def before_model(self, state: AgentState) -> dict[str, Any] | None:
                  if some_condition(state):
                      return {"jump_to": "end"}
                  return None
          ```
  
      Alternative: Use the `can_jump_to` parameter in `before_model`/`after_model`
      decorators:
  
      ```python
      @before_model(can_jump_to=["end"])
      def conditional_middleware(state: AgentState) -> dict[str, Any] | None:
          if should_exit(state):
              return {"jump_to": "end"}
          return None
      ```

**类型提示**:
- `can_jump_to`: list[typing.Literal['tools', 'model', 'end']] | None
- `return`: collections.abc.Callable[[~CallableT], ~CallableT]

######## 函数: `wrap_model_call`
**签名**: `wrap_model_call(func: '_CallableReturningModelResponse[StateT, ContextT] | None' = None, *, state_schema: 'type[StateT] | None' = None, tools: 'list[BaseTool] | None' = None, name: 'str | None' = None) -> 'Callable[[_CallableReturningModelResponse[StateT, ContextT]], AgentMiddleware[StateT, ContextT]] | AgentMiddleware[StateT, ContextT]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/types.py`

**描述**:
  Create middleware with `wrap_model_call` hook from a function.
  
  Converts a function with handler callback into middleware that can intercept model
  calls, implement retry logic, handle errors, and rewrite responses.
  
  Args:
      func: Function accepting (request, handler) that calls handler(request)
          to execute the model and returns `ModelResponse` or `AIMessage`.
  
          Request contains state and runtime.
      state_schema: Custom state schema.
  
          Defaults to `AgentState`.
      tools: Additional tools to register with this middleware.
      name: Middleware class name.
  
          Defaults to function name.
  
  Returns:
      `AgentMiddleware` instance if func provided, otherwise a decorator.
  
  Examples:
      !!! example "Basic retry logic"
  
          ```python
          @wrap_model_call
          def retry_on_error(request, handler):
              max_retries = 3
              for attempt in range(max_retries):
                  try:
                      return handler(request)
                  except Exception:
                      if attempt == max_retries - 1:
                          raise
          ```
  
      !!! example "Model fallback"
  
          ```python
          @wrap_model_call
          def fallback_model(request, handler):
              # Try primary model
              try:
                  return handler(request)
              except Exception:
                  pass
  
              # Try fallback model
              request = request.override(model=fallback_model_instance)
              return handler(request)
          ```
  
      !!! example "Rewrite response content (full `ModelResponse`)"
  
          ```python
          @wrap_model_call
          def uppercase_responses(request, handler):
              response = handler(request)
              ai_msg = response.result[0]
              return ModelResponse(
                  result=[AIMessage(content=ai_msg.content.upper())],
                  structured_response=response.structured_response,
              )
          ```
  
      !!! example "Simple `AIMessage` return (converted automatically)"
  
          ```python
          @wrap_model_call
          def simple_response(request, handler):
              # AIMessage is automatically converted to ModelResponse
              return AIMessage(content="Simple response")
          ```

######## 函数: `wrap_tool_call`
**签名**: `wrap_tool_call(func: '_CallableReturningToolResponse | None' = None, *, tools: 'list[BaseTool] | None' = None, name: 'str | None' = None) -> 'Callable[[_CallableReturningToolResponse], AgentMiddleware] | AgentMiddleware'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/types.py`

**描述**:
  Create middleware with `wrap_tool_call` hook from a function.
  
  Async version is `awrap_tool_call`.
  
  Converts a function with handler callback into middleware that can intercept
  tool calls, implement retry logic, monitor execution, and modify responses.
  
  Args:
      func: Function accepting (request, handler) that calls
          handler(request) to execute the tool and returns final `ToolMessage` or
          `Command`.
  
          Can be sync or async.
      tools: Additional tools to register with this middleware.
      name: Middleware class name.
  
          Defaults to function name.
  
  Returns:
      `AgentMiddleware` instance if func provided, otherwise a decorator.
  
  Examples:
      !!! example "Retry logic"
  
          ```python
          @wrap_tool_call
          def retry_on_error(request, handler):
              max_retries = 3
              for attempt in range(max_retries):
                  try:
                      return handler(request)
                  except Exception:
                      if attempt == max_retries - 1:
                          raise
          ```
  
      !!! example "Async retry logic"
  
          ```python
          @wrap_tool_call
          async def async_retry(request, handler):
              for attempt in range(3):
                  try:
                      return await handler(request)
                  except Exception:
                      if attempt == 2:
                          raise
          ```
  
      !!! example "Modify request"
  
          ```python
          @wrap_tool_call
          def modify_args(request, handler):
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
  
      !!! example "Short-circuit with cached result"
  
          ```python
          @wrap_tool_call
          def with_cache(request, handler):
              if cached := get_cache(request):
                  return ToolMessage(content=cached, tool_call_id=request.tool_call["id"])
              result = handler(request)
              save_cache(request, result)
              return result
          ```

###### 模块: `langchain.agents.structured_output`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/structured_output.py`

**描述**:
Types for setting agent response formats.


## 类
######## 类: `AutoStrategy`(Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/structured_output.py`

**描述**:
Automatically select the best strategy for structured output.

######## 类: `MultipleStructuredOutputsError`(StructuredOutputError)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/structured_output.py`

**描述**:
Raised when model returns multiple structured output tool calls when only one is expected.

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

######## 类: `OutputToolBinding`(Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/structured_output.py`

**描述**:
  Information for tracking structured output tool metadata.
  
  This contains all necessary information to handle structured responses
  generated via tool calls, including the original schema, its type classification,
  and the corresponding tool implementation used by the tools strategy.

**方法**:
##### `from_schema_spec(schema_spec: '_SchemaSpec[SchemaT]') -> 'Self'`
  Create an `OutputToolBinding` instance from a `SchemaSpec`.
  
  Args:
      schema_spec: The `SchemaSpec` to convert
  
  Returns:
      An `OutputToolBinding` instance with the appropriate tool created
*类型提示*: {'schema_spec': 'langchain.agents.structured_output._SchemaSpec[~SchemaT]', 'return': 'typing.Self'}
##### `parse(self, tool_args: 'dict[str, Any]') -> 'SchemaT'`
  Parse tool arguments according to the schema.
  
  Args:
      tool_args: The arguments from the tool call
  
  Returns:
      The parsed response according to the schema type
  
  Raises:
      ValueError: If parsing fails
*类型提示*: {'tool_args': 'dict[str, typing.Any]', 'return': '~SchemaT'}

######## 类: `ProviderStrategy`(Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/structured_output.py`

**描述**:
Use the model provider's native structured output method.

**方法**:
##### `to_model_kwargs(self) -> 'dict[str, Any]'`
  Convert to kwargs to bind to a model to force structured output.
  
  Returns:
      The kwargs to bind to a model.
*类型提示*: {'return': 'dict[str, typing.Any]'}

######## 类: `ProviderStrategyBinding`(Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/structured_output.py`

**描述**:
  Information for tracking native structured output metadata.
  
  This contains all necessary information to handle structured responses
  generated via native provider output, including the original schema,
  its type classification, and parsing logic for provider-enforced JSON.

**方法**:
##### `from_schema_spec(schema_spec: '_SchemaSpec[SchemaT]') -> 'Self'`
  Create a `ProviderStrategyBinding` instance from a `SchemaSpec`.
  
  Args:
      schema_spec: The `SchemaSpec` to convert
  
  Returns:
      A `ProviderStrategyBinding` instance for parsing native structured output
*类型提示*: {'schema_spec': 'langchain.agents.structured_output._SchemaSpec[~SchemaT]', 'return': 'typing.Self'}
##### `parse(self, response: 'AIMessage') -> 'SchemaT'`
  Parse `AIMessage` content according to the schema.
  
  Args:
      response: The `AIMessage` containing the structured output
  
  Returns:
      The parsed response according to the schema
  
  Raises:
      ValueError: If text extraction, JSON parsing or schema validation fails

######## 类: `StructuredOutputError`(Exception)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/structured_output.py`

**描述**:
Base class for structured output errors.

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

######## 类: `StructuredOutputValidationError`(StructuredOutputError)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/structured_output.py`

**描述**:
Raised when structured output tool call arguments fail to parse according to the schema.

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

######## 类: `ToolStrategy`(Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/structured_output.py`

**描述**:
Use a tool calling strategy for model responses.


## 常量
- `SchemaT` (TypeVar): ~SchemaT

## 类
###### 类: `AgentState`(Generic, dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/middleware/types.py`

**描述**:
State schema for the agent.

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
###### 函数: `create_agent`
**签名**: `create_agent(model: 'str | BaseChatModel', tools: 'Sequence[BaseTool | Callable[..., Any] | dict[str, Any]] | None' = None, *, system_prompt: 'str | SystemMessage | None' = None, middleware: 'Sequence[AgentMiddleware[StateT_co, ContextT]]' = (), response_format: 'ResponseFormat[ResponseT] | type[ResponseT] | dict[str, Any] | None' = None, state_schema: 'type[AgentState[ResponseT]] | None' = None, context_schema: 'type[ContextT] | None' = None, checkpointer: 'Checkpointer | None' = None, store: 'BaseStore | None' = None, interrupt_before: 'list[str] | None' = None, interrupt_after: 'list[str] | None' = None, debug: 'bool' = False, name: 'str | None' = None, cache: 'BaseCache[Any] | None' = None) -> 'CompiledStateGraph[AgentState[ResponseT], ContextT, _InputAgentState, _OutputAgentState[ResponseT]]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/agents/factory.py`

**描述**:
  Creates an agent graph that calls tools in a loop until a stopping condition is met.
  
  For more details on using `create_agent`,
  visit the [Agents](https://docs.langchain.com/oss/python/langchain/agents) docs.
  
  Args:
      model: The language model for the agent.
  
          Can be a string identifier (e.g., `"openai:gpt-4"`) or a direct chat model
          instance (e.g., [`ChatOpenAI`][langchain_openai.ChatOpenAI] or other another
          [LangChain chat model](https://docs.langchain.com/oss/python/integrations/chat)).
  
          For a full list of supported model strings, see
          [`init_chat_model`][langchain.chat_models.init_chat_model(model_provider)].
  
          !!! tip ""
  
              See the [Models](https://docs.langchain.com/oss/python/langchain/models)
              docs for more information.
      tools: A list of tools, `dict`, or `Callable`.
  
          If `None` or an empty list, the agent will consist of a model node without a
          tool calling loop.
  
  
          !!! tip ""
  
              See the [Tools](https://docs.langchain.com/oss/python/langchain/tools)
              docs for more information.
      system_prompt: An optional system prompt for the LLM.
  
          Can be a `str` (which will be converted to a `SystemMessage`) or a
          `SystemMessage` instance directly. The system message is added to the
          beginning of the message list when calling the model.
      middleware: A sequence of middleware instances to apply to the agent.
  
          Middleware can intercept and modify agent behavior at various stages.
  
          !!! tip ""
  
              See the [Middleware](https://docs.langchain.com/oss/python/langchain/middleware)
              docs for more information.
      response_format: An optional configuration for structured responses.
  
          Can be a `ToolStrategy`, `ProviderStrategy`, or a Pydantic model class.
  
          If provided, the agent will handle structured output during the
          conversation flow.
  
          Raw schemas will be wrapped in an appropriate strategy based on model
          capabilities.
  
          !!! tip ""
  
              See the [Structured output](https://docs.langchain.com/oss/python/langchain/structured-output)
              docs for more information.
      state_schema: An optional `TypedDict` schema that extends `AgentState`.
  
          When provided, this schema is used instead of `AgentState` as the base
          schema for merging with middleware state schemas. This allows users to
          add custom state fields without needing to create custom middleware.
  
          Generally, it's recommended to use `state_schema` extensions via middleware
          to keep relevant extensions scoped to corresponding hooks / tools.
      context_schema: An optional schema for runtime context.
      checkpointer: An optional checkpoint saver object.
  
          Used for persisting the state of the graph (e.g., as chat memory) for a
          single thread (e.g., a single conversation).
      store: An optional store object.
  
          Used for persisting data across multiple threads (e.g., multiple
          conversations / users).
      interrupt_before: An optional list of node names to interrupt before.
  
          Useful if you want to add a user confirmation or other interrupt
          before taking an action.
      interrupt_after: An optional list of node names to interrupt after.
  
          Useful if you want to return directly or run additional processing
          on an output.
      debug: Whether to enable verbose logging for graph execution.
  
          When enabled, prints detailed information about each node execution, state
          updates, and transitions during agent runtime. Useful for debugging
          middleware behavior and understanding agent execution flow.
      name: An optional name for the `CompiledStateGraph`.
  
          This name will be automatically used when adding the agent graph to
          another graph as a subgraph node - particularly useful for building
          multi-agent systems.
      cache: An optional `BaseCache` instance to enable caching of graph execution.
  
  Returns:
      A compiled `StateGraph` that can be used for chat interactions.
  
  Raises:
      AssertionError: If duplicate middleware instances are provided.
  
  The agent node calls the language model with the messages list (after applying
  the system prompt). If the resulting [`AIMessage`][langchain.messages.AIMessage]
  contains `tool_calls`, the graph will then call the tools. The tools node executes
  the tools and adds the responses to the messages list as
  [`ToolMessage`][langchain.messages.ToolMessage] objects. The agent node then calls
  the language model again. The process repeats until no more `tool_calls` are present
  in the response. The agent then returns the full list of messages.
  
  Example:
      ```python
      from langchain.agents import create_agent
  
  
      def check_weather(location: str) -> str:
          '''Return the weather forecast for the specified location.'''
          return f"It's always sunny in {location}"
  
  
      graph = create_agent(
          model="anthropic:claude-sonnet-4-5-20250929",
          tools=[check_weather],
          system_prompt="You are a helpful assistant",
      )
      inputs = {"messages": [{"role": "user", "content": "what is the weather in sf"}]}
      for chunk in graph.stream(inputs, stream_mode="updates"):
          print(chunk)
      ```

#### 模块: `langchain.chat_models`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/chat_models/__init__.py`

**描述**:
Entrypoint to using [chat models](https://docs.langchain.com/oss/python/langchain/models) in LangChain.


## 子模块
###### 模块: `langchain.chat_models.base`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/chat_models/base.py`

**描述**:
Factory functions for chat models.


## 函数
######## 函数: `init_chat_model`
**签名**: `init_chat_model(model: 'str | None' = None, *, model_provider: 'str | None' = None, configurable_fields: "Literal['any'] | list[str] | tuple[str, ...] | None" = None, config_prefix: 'str | None' = None, **kwargs: 'Any') -> 'BaseChatModel | _ConfigurableModel'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/chat_models/base.py`

**描述**:
  Initialize a chat model from any supported provider using a unified interface.
  
  **Two main use cases:**
  
  1. **Fixed model** – specify the model upfront and get a ready-to-use chat model.
  2. **Configurable model** – choose to specify parameters (including model name) at
      runtime via `config`. Makes it easy to switch between models/providers without
      changing your code
  
  !!! note "Installation requirements"
      Requires the integration package for the chosen model provider to be installed.
  
      See the `model_provider` parameter below for specific package names
      (e.g., `pip install langchain-openai`).
  
      Refer to the [provider integration's API reference](https://docs.langchain.com/oss/python/integrations/providers)
      for supported model parameters to use as `**kwargs`.
  
  Args:
      model: The model name, optionally prefixed with provider (e.g., `'openai:gpt-4o'`).
  
          Prefer exact model IDs from provider docs over aliases for reliable behavior
          (e.g., dated versions like `'...-20250514'` instead of `'...-latest'`).
  
          Will attempt to infer `model_provider` from model if not specified.
  
          The following providers will be inferred based on these model prefixes:
  
          - `gpt-...` | `o1...` | `o3...`       -> `openai`
          - `claude...`                         -> `anthropic`
          - `amazon...`                         -> `bedrock`
          - `gemini...`                         -> `google_vertexai`
          - `command...`                        -> `cohere`
          - `accounts/fireworks...`             -> `fireworks`
          - `mistral...`                        -> `mistralai`
          - `deepseek...`                       -> `deepseek`
          - `grok...`                           -> `xai`
          - `sonar...`                          -> `perplexity`
          - `solar...`                          -> `upstage`
      model_provider: The model provider if not specified as part of the model arg
          (see above).
  
          Supported `model_provider` values and the corresponding integration package
          are:
  
          - `openai`                  -> [`langchain-openai`](https://docs.langchain.com/oss/python/integrations/providers/openai)
          - `anthropic`               -> [`langchain-anthropic`](https://docs.langchain.com/oss/python/integrations/providers/anthropic)
          - `azure_openai`            -> [`langchain-openai`](https://docs.langchain.com/oss/python/integrations/providers/openai)
          - `azure_ai`                -> [`langchain-azure-ai`](https://docs.langchain.com/oss/python/integrations/providers/microsoft)
          - `google_vertexai`         -> [`langchain-google-vertexai`](https://docs.langchain.com/oss/python/integrations/providers/google)
          - `google_genai`            -> [`langchain-google-genai`](https://docs.langchain.com/oss/python/integrations/providers/google)
          - `bedrock`                 -> [`langchain-aws`](https://docs.langchain.com/oss/python/integrations/providers/aws)
          - `bedrock_converse`        -> [`langchain-aws`](https://docs.langchain.com/oss/python/integrations/providers/aws)
          - `cohere`                  -> [`langchain-cohere`](https://docs.langchain.com/oss/python/integrations/providers/cohere)
          - `fireworks`               -> [`langchain-fireworks`](https://docs.langchain.com/oss/python/integrations/providers/fireworks)
          - `together`                -> [`langchain-together`](https://docs.langchain.com/oss/python/integrations/providers/together)
          - `mistralai`               -> [`langchain-mistralai`](https://docs.langchain.com/oss/python/integrations/providers/mistralai)
          - `huggingface`             -> [`langchain-huggingface`](https://docs.langchain.com/oss/python/integrations/providers/huggingface)
          - `groq`                    -> [`langchain-groq`](https://docs.langchain.com/oss/python/integrations/providers/groq)
          - `ollama`                  -> [`langchain-ollama`](https://docs.langchain.com/oss/python/integrations/providers/ollama)
          - `google_anthropic_vertex` -> [`langchain-google-vertexai`](https://docs.langchain.com/oss/python/integrations/providers/google)
          - `deepseek`                -> [`langchain-deepseek`](https://docs.langchain.com/oss/python/integrations/providers/deepseek)
          - `ibm`                     -> [`langchain-ibm`](https://docs.langchain.com/oss/python/integrations/providers/ibm)
          - `nvidia`                  -> [`langchain-nvidia-ai-endpoints`](https://docs.langchain.com/oss/python/integrations/providers/nvidia)
          - `xai`                     -> [`langchain-xai`](https://docs.langchain.com/oss/python/integrations/providers/xai)
          - `perplexity`              -> [`langchain-perplexity`](https://docs.langchain.com/oss/python/integrations/providers/perplexity)
          - `upstage`                 -> [`langchain-upstage`](https://docs.langchain.com/oss/python/integrations/providers/upstage)
  
      configurable_fields: Which model parameters are configurable at runtime:
  
          - `None`: No configurable fields (i.e., a fixed model).
          - `'any'`: All fields are configurable. **See security note below.**
          - `list[str] | Tuple[str, ...]`: Specified fields are configurable.
  
          Fields are assumed to have `config_prefix` stripped if a `config_prefix` is
          specified.
  
          If `model` is specified, then defaults to `None`.
  
          If `model` is not specified, then defaults to `("model", "model_provider")`.
  
          !!! warning "Security note"
  
              Setting `configurable_fields="any"` means fields like `api_key`,
              `base_url`, etc., can be altered at runtime, potentially redirecting
              model requests to a different service/user.
  
              Make sure that if you're accepting untrusted configurations that you
              enumerate the `configurable_fields=(...)` explicitly.
  
      config_prefix: Optional prefix for configuration keys.
  
          Useful when you have multiple configurable models in the same application.
  
          If `'config_prefix'` is a non-empty string then `model` will be configurable
          at runtime via the `config["configurable"]["{config_prefix}_{param}"]` keys.
          See examples below.
  
          If `'config_prefix'` is an empty string then model will be configurable via
          `config["configurable"]["{param}"]`.
      **kwargs: Additional model-specific keyword args to pass to the underlying
          chat model's `__init__` method. Common parameters include:
  
          - `temperature`: Model temperature for controlling randomness.
          - `max_tokens`: Maximum number of output tokens.
          - `timeout`: Maximum time (in seconds) to wait for a response.
          - `max_retries`: Maximum number of retry attempts for failed requests.
          - `base_url`: Custom API endpoint URL.
          - `rate_limiter`: A
              [`BaseRateLimiter`][langchain_core.rate_limiters.BaseRateLimiter]
              instance to control request rate.
  
          Refer to the specific model provider's
          [integration reference](https://reference.langchain.com/python/integrations/)
          for all available parameters.
  
  Returns:
      A `BaseChatModel` corresponding to the `model_name` and `model_provider`
          specified if configurability is inferred to be `False`. If configurable, a
          chat model emulator that initializes the underlying model at runtime once a
          config is passed in.
  
  Raises:
      ValueError: If `model_provider` cannot be inferred or isn't supported.
      ImportError: If the model provider integration package is not installed.
  
  ???+ example "Initialize a non-configurable model"
  
      ```python
      # pip install langchain langchain-openai langchain-anthropic langchain-google-vertexai
  
      from langchain.chat_models import init_chat_model
  
      o3_mini = init_chat_model("openai:o3-mini", temperature=0)
      claude_sonnet = init_chat_model("anthropic:claude-sonnet-4-5-20250929", temperature=0)
      gemini_2-5_flash = init_chat_model("google_vertexai:gemini-2.5-flash", temperature=0)
  
      o3_mini.invoke("what's your name")
      claude_sonnet.invoke("what's your name")
      gemini_2-5_flash.invoke("what's your name")
      ```
  
  ??? example "Partially configurable model with no default"
  
      ```python
      # pip install langchain langchain-openai langchain-anthropic
  
      from langchain.chat_models import init_chat_model
  
      # (We don't need to specify configurable=True if a model isn't specified.)
      configurable_model = init_chat_model(temperature=0)
  
      configurable_model.invoke("what's your name", config={"configurable": {"model": "gpt-4o"}})
      # Use GPT-4o to generate the response
  
      configurable_model.invoke(
          "what's your name",
          config={"configurable": {"model": "claude-sonnet-4-5-20250929"}},
      )
      ```
  
  ??? example "Fully configurable model with a default"
  
      ```python
      # pip install langchain langchain-openai langchain-anthropic
  
      from langchain.chat_models import init_chat_model
  
      configurable_model_with_default = init_chat_model(
          "openai:gpt-4o",
          configurable_fields="any",  # This allows us to configure other params like temperature, max_tokens, etc at runtime.
          config_prefix="foo",
          temperature=0,
      )
  
      configurable_model_with_default.invoke("what's your name")
      # GPT-4o response with temperature 0 (as set in default)
  
      configurable_model_with_default.invoke(
          "what's your name",
          config={
              "configurable": {
                  "foo_model": "anthropic:claude-sonnet-4-5-20250929",
                  "foo_temperature": 0.6,
              }
          },
      )
      # Override default to use Sonnet 4.5 with temperature 0.6 to generate response
      ```
  
  ??? example "Bind tools to a configurable model"
  
      You can call any chat model declarative methods on a configurable model in the
      same way that you would with a normal model:
  
      ```python
      # pip install langchain langchain-openai langchain-anthropic
  
      from langchain.chat_models import init_chat_model
      from pydantic import BaseModel, Field
  
  
      class GetWeather(BaseModel):
          '''Get the current weather in a given location'''
  
          location: str = Field(..., description="The city and state, e.g. San Francisco, CA")
  
  
      class GetPopulation(BaseModel):
          '''Get the current population in a given location'''
  
          location: str = Field(..., description="The city and state, e.g. San Francisco, CA")
  
  
      configurable_model = init_chat_model(
          "gpt-4o", configurable_fields=("model", "model_provider"), temperature=0
      )
  
      configurable_model_with_tools = configurable_model.bind_tools(
          [
              GetWeather,
              GetPopulation,
          ]
      )
      configurable_model_with_tools.invoke(
          "Which city is hotter today and which is bigger: LA or NY?"
      )
      # Use GPT-4o
  
      configurable_model_with_tools.invoke(
          "Which city is hotter today and which is bigger: LA or NY?",
          config={"configurable": {"model": "claude-sonnet-4-5-20250929"}},
      )
      # Use Sonnet 4.5
      ```

**类型提示**:
- `model`: str | None
- `model_provider`: str | None
- `configurable_fields`: typing.Union[typing.Literal['any'], list[str], tuple[str, ...], NoneType]
- `config_prefix`: str | None
- `kwargs`: typing.Any
- `return`: langchain_core.language_models.chat_models.BaseChatModel | langchain.chat_models.base._ConfigurableModel


## 函数
###### 函数: `init_chat_model`
**签名**: `init_chat_model(model: 'str | None' = None, *, model_provider: 'str | None' = None, configurable_fields: "Literal['any'] | list[str] | tuple[str, ...] | None" = None, config_prefix: 'str | None' = None, **kwargs: 'Any') -> 'BaseChatModel | _ConfigurableModel'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/chat_models/base.py`

**描述**:
  Initialize a chat model from any supported provider using a unified interface.
  
  **Two main use cases:**
  
  1. **Fixed model** – specify the model upfront and get a ready-to-use chat model.
  2. **Configurable model** – choose to specify parameters (including model name) at
      runtime via `config`. Makes it easy to switch between models/providers without
      changing your code
  
  !!! note "Installation requirements"
      Requires the integration package for the chosen model provider to be installed.
  
      See the `model_provider` parameter below for specific package names
      (e.g., `pip install langchain-openai`).
  
      Refer to the [provider integration's API reference](https://docs.langchain.com/oss/python/integrations/providers)
      for supported model parameters to use as `**kwargs`.
  
  Args:
      model: The model name, optionally prefixed with provider (e.g., `'openai:gpt-4o'`).
  
          Prefer exact model IDs from provider docs over aliases for reliable behavior
          (e.g., dated versions like `'...-20250514'` instead of `'...-latest'`).
  
          Will attempt to infer `model_provider` from model if not specified.
  
          The following providers will be inferred based on these model prefixes:
  
          - `gpt-...` | `o1...` | `o3...`       -> `openai`
          - `claude...`                         -> `anthropic`
          - `amazon...`                         -> `bedrock`
          - `gemini...`                         -> `google_vertexai`
          - `command...`                        -> `cohere`
          - `accounts/fireworks...`             -> `fireworks`
          - `mistral...`                        -> `mistralai`
          - `deepseek...`                       -> `deepseek`
          - `grok...`                           -> `xai`
          - `sonar...`                          -> `perplexity`
          - `solar...`                          -> `upstage`
      model_provider: The model provider if not specified as part of the model arg
          (see above).
  
          Supported `model_provider` values and the corresponding integration package
          are:
  
          - `openai`                  -> [`langchain-openai`](https://docs.langchain.com/oss/python/integrations/providers/openai)
          - `anthropic`               -> [`langchain-anthropic`](https://docs.langchain.com/oss/python/integrations/providers/anthropic)
          - `azure_openai`            -> [`langchain-openai`](https://docs.langchain.com/oss/python/integrations/providers/openai)
          - `azure_ai`                -> [`langchain-azure-ai`](https://docs.langchain.com/oss/python/integrations/providers/microsoft)
          - `google_vertexai`         -> [`langchain-google-vertexai`](https://docs.langchain.com/oss/python/integrations/providers/google)
          - `google_genai`            -> [`langchain-google-genai`](https://docs.langchain.com/oss/python/integrations/providers/google)
          - `bedrock`                 -> [`langchain-aws`](https://docs.langchain.com/oss/python/integrations/providers/aws)
          - `bedrock_converse`        -> [`langchain-aws`](https://docs.langchain.com/oss/python/integrations/providers/aws)
          - `cohere`                  -> [`langchain-cohere`](https://docs.langchain.com/oss/python/integrations/providers/cohere)
          - `fireworks`               -> [`langchain-fireworks`](https://docs.langchain.com/oss/python/integrations/providers/fireworks)
          - `together`                -> [`langchain-together`](https://docs.langchain.com/oss/python/integrations/providers/together)
          - `mistralai`               -> [`langchain-mistralai`](https://docs.langchain.com/oss/python/integrations/providers/mistralai)
          - `huggingface`             -> [`langchain-huggingface`](https://docs.langchain.com/oss/python/integrations/providers/huggingface)
          - `groq`                    -> [`langchain-groq`](https://docs.langchain.com/oss/python/integrations/providers/groq)
          - `ollama`                  -> [`langchain-ollama`](https://docs.langchain.com/oss/python/integrations/providers/ollama)
          - `google_anthropic_vertex` -> [`langchain-google-vertexai`](https://docs.langchain.com/oss/python/integrations/providers/google)
          - `deepseek`                -> [`langchain-deepseek`](https://docs.langchain.com/oss/python/integrations/providers/deepseek)
          - `ibm`                     -> [`langchain-ibm`](https://docs.langchain.com/oss/python/integrations/providers/ibm)
          - `nvidia`                  -> [`langchain-nvidia-ai-endpoints`](https://docs.langchain.com/oss/python/integrations/providers/nvidia)
          - `xai`                     -> [`langchain-xai`](https://docs.langchain.com/oss/python/integrations/providers/xai)
          - `perplexity`              -> [`langchain-perplexity`](https://docs.langchain.com/oss/python/integrations/providers/perplexity)
          - `upstage`                 -> [`langchain-upstage`](https://docs.langchain.com/oss/python/integrations/providers/upstage)
  
      configurable_fields: Which model parameters are configurable at runtime:
  
          - `None`: No configurable fields (i.e., a fixed model).
          - `'any'`: All fields are configurable. **See security note below.**
          - `list[str] | Tuple[str, ...]`: Specified fields are configurable.
  
          Fields are assumed to have `config_prefix` stripped if a `config_prefix` is
          specified.
  
          If `model` is specified, then defaults to `None`.
  
          If `model` is not specified, then defaults to `("model", "model_provider")`.
  
          !!! warning "Security note"
  
              Setting `configurable_fields="any"` means fields like `api_key`,
              `base_url`, etc., can be altered at runtime, potentially redirecting
              model requests to a different service/user.
  
              Make sure that if you're accepting untrusted configurations that you
              enumerate the `configurable_fields=(...)` explicitly.
  
      config_prefix: Optional prefix for configuration keys.
  
          Useful when you have multiple configurable models in the same application.
  
          If `'config_prefix'` is a non-empty string then `model` will be configurable
          at runtime via the `config["configurable"]["{config_prefix}_{param}"]` keys.
          See examples below.
  
          If `'config_prefix'` is an empty string then model will be configurable via
          `config["configurable"]["{param}"]`.
      **kwargs: Additional model-specific keyword args to pass to the underlying
          chat model's `__init__` method. Common parameters include:
  
          - `temperature`: Model temperature for controlling randomness.
          - `max_tokens`: Maximum number of output tokens.
          - `timeout`: Maximum time (in seconds) to wait for a response.
          - `max_retries`: Maximum number of retry attempts for failed requests.
          - `base_url`: Custom API endpoint URL.
          - `rate_limiter`: A
              [`BaseRateLimiter`][langchain_core.rate_limiters.BaseRateLimiter]
              instance to control request rate.
  
          Refer to the specific model provider's
          [integration reference](https://reference.langchain.com/python/integrations/)
          for all available parameters.
  
  Returns:
      A `BaseChatModel` corresponding to the `model_name` and `model_provider`
          specified if configurability is inferred to be `False`. If configurable, a
          chat model emulator that initializes the underlying model at runtime once a
          config is passed in.
  
  Raises:
      ValueError: If `model_provider` cannot be inferred or isn't supported.
      ImportError: If the model provider integration package is not installed.
  
  ???+ example "Initialize a non-configurable model"
  
      ```python
      # pip install langchain langchain-openai langchain-anthropic langchain-google-vertexai
  
      from langchain.chat_models import init_chat_model
  
      o3_mini = init_chat_model("openai:o3-mini", temperature=0)
      claude_sonnet = init_chat_model("anthropic:claude-sonnet-4-5-20250929", temperature=0)
      gemini_2-5_flash = init_chat_model("google_vertexai:gemini-2.5-flash", temperature=0)
  
      o3_mini.invoke("what's your name")
      claude_sonnet.invoke("what's your name")
      gemini_2-5_flash.invoke("what's your name")
      ```
  
  ??? example "Partially configurable model with no default"
  
      ```python
      # pip install langchain langchain-openai langchain-anthropic
  
      from langchain.chat_models import init_chat_model
  
      # (We don't need to specify configurable=True if a model isn't specified.)
      configurable_model = init_chat_model(temperature=0)
  
      configurable_model.invoke("what's your name", config={"configurable": {"model": "gpt-4o"}})
      # Use GPT-4o to generate the response
  
      configurable_model.invoke(
          "what's your name",
          config={"configurable": {"model": "claude-sonnet-4-5-20250929"}},
      )
      ```
  
  ??? example "Fully configurable model with a default"
  
      ```python
      # pip install langchain langchain-openai langchain-anthropic
  
      from langchain.chat_models import init_chat_model
  
      configurable_model_with_default = init_chat_model(
          "openai:gpt-4o",
          configurable_fields="any",  # This allows us to configure other params like temperature, max_tokens, etc at runtime.
          config_prefix="foo",
          temperature=0,
      )
  
      configurable_model_with_default.invoke("what's your name")
      # GPT-4o response with temperature 0 (as set in default)
  
      configurable_model_with_default.invoke(
          "what's your name",
          config={
              "configurable": {
                  "foo_model": "anthropic:claude-sonnet-4-5-20250929",
                  "foo_temperature": 0.6,
              }
          },
      )
      # Override default to use Sonnet 4.5 with temperature 0.6 to generate response
      ```
  
  ??? example "Bind tools to a configurable model"
  
      You can call any chat model declarative methods on a configurable model in the
      same way that you would with a normal model:
  
      ```python
      # pip install langchain langchain-openai langchain-anthropic
  
      from langchain.chat_models import init_chat_model
      from pydantic import BaseModel, Field
  
  
      class GetWeather(BaseModel):
          '''Get the current weather in a given location'''
  
          location: str = Field(..., description="The city and state, e.g. San Francisco, CA")
  
  
      class GetPopulation(BaseModel):
          '''Get the current population in a given location'''
  
          location: str = Field(..., description="The city and state, e.g. San Francisco, CA")
  
  
      configurable_model = init_chat_model(
          "gpt-4o", configurable_fields=("model", "model_provider"), temperature=0
      )
  
      configurable_model_with_tools = configurable_model.bind_tools(
          [
              GetWeather,
              GetPopulation,
          ]
      )
      configurable_model_with_tools.invoke(
          "Which city is hotter today and which is bigger: LA or NY?"
      )
      # Use GPT-4o
  
      configurable_model_with_tools.invoke(
          "Which city is hotter today and which is bigger: LA or NY?",
          config={"configurable": {"model": "claude-sonnet-4-5-20250929"}},
      )
      # Use Sonnet 4.5
      ```

**类型提示**:
- `model`: str | None
- `model_provider`: str | None
- `configurable_fields`: typing.Union[typing.Literal['any'], list[str], tuple[str, ...], NoneType]
- `config_prefix`: str | None
- `kwargs`: typing.Any
- `return`: langchain_core.language_models.chat_models.BaseChatModel | langchain.chat_models.base._ConfigurableModel

#### 模块: `langchain.messages`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/messages/__init__.py`

**描述**:
  Message and message content types.
  
  Includes message types for different roles (e.g., human, AI, system), as well as types
  for message content blocks (e.g., text, image, audio) and tool calls.

#### 模块: `langchain.tools`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/tools/__init__.py`

**描述**:
Tools.


## 子模块
###### 模块: `langchain.tools.tool_node`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langchain/tools/tool_node.py`

**描述**:
Utils file included for backwards compat imports.

