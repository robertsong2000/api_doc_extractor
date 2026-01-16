# LangGraph

**生成时间**: 2026-01-16T13:53:20.836669

## 目录

1. [langgraph](#langgraph)

---

## 模块: `langgraph`


## 子模块
#### 模块: `langgraph.cache`


## 子模块
###### 模块: `langgraph.cache.base`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/cache/base/__init__.py`


## 类
######## 类: `BaseCache`(ABC, Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/cache/base/__init__.py`

**描述**:
Base class for a cache.

**属性**:
- `serde`: JsonPlusSerializer

**方法**:
##### `aclear(self, namespaces: 'Sequence[Namespace] | None' = None) -> 'None'`
  Asynchronously delete the cached values for the given namespaces.
  If no namespaces are provided, clear all cached values.
*类型提示*: {'namespaces': 'collections.abc.Sequence[tuple[str, ...]] | None', 'return': "<class 'NoneType'>"}
##### `aget(self, keys: 'Sequence[FullKey]') -> 'dict[FullKey, ValueT]'`
Asynchronously get the cached values for the given keys.
*类型提示*: {'keys': 'collections.abc.Sequence[tuple[tuple[str, ...], str]]', 'return': 'dict[tuple[tuple[str, ...], str], ~ValueT]'}
##### `aset(self, pairs: 'Mapping[FullKey, tuple[ValueT, int | None]]') -> 'None'`
Asynchronously set the cached values for the given keys and TTLs.
*类型提示*: {'pairs': 'collections.abc.Mapping[tuple[tuple[str, ...], str], tuple[~ValueT, int | None]]', 'return': "<class 'NoneType'>"}
##### `clear(self, namespaces: 'Sequence[Namespace] | None' = None) -> 'None'`
  Delete the cached values for the given namespaces.
  If no namespaces are provided, clear all cached values.
*类型提示*: {'namespaces': 'collections.abc.Sequence[tuple[str, ...]] | None', 'return': "<class 'NoneType'>"}
##### `get(self, keys: 'Sequence[FullKey]') -> 'dict[FullKey, ValueT]'`
Get the cached values for the given keys.
*类型提示*: {'keys': 'collections.abc.Sequence[tuple[tuple[str, ...], str]]', 'return': 'dict[tuple[tuple[str, ...], str], ~ValueT]'}
##### `set(self, pairs: 'Mapping[FullKey, tuple[ValueT, int | None]]') -> 'None'`
Set the cached values for the given keys and TTLs.
*类型提示*: {'pairs': 'collections.abc.Mapping[tuple[tuple[str, ...], str], tuple[~ValueT, int | None]]', 'return': "<class 'NoneType'>"}


## 常量
- `ValueT` (TypeVar): ~ValueT
#### 模块: `langgraph.channels`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/__init__.py`


## 子模块
###### 模块: `langgraph.channels.any_value`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/any_value.py`


## 类
######## 类: `AnyValue`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/any_value.py`

**描述**:
  Stores the last value received, assumes that if multiple values are
  received, they are all equal.

**属性**:
- `key`: member_descriptor
- `typ`: member_descriptor
- `value`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> 'Value'`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': '~Value'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> 'Self'`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: 'Value') -> 'Self'`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': '~Value', 'return': 'typing.Self'}
##### `get(self) -> 'Value'`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> 'bool'`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: 'Sequence[Value]') -> 'bool'`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Value]', 'return': "<class 'bool'>"}

###### 模块: `langgraph.channels.base`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/base.py`


## 类
######## 类: `BaseChannel`(Generic, ABC)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/base.py`

**描述**:
Base class for all channels.

**属性**:
- `key`: member_descriptor
- `typ`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> 'Checkpoint | Any'`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': 'typing.Union[~Checkpoint, typing.Any]'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> 'Self'`
  Return a copy of the channel.
  
  By default, delegates to `checkpoint()` and `from_checkpoint()`.
  
  Subclasses can override this method with a more efficient implementation.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: 'Checkpoint | Any') -> 'Self'`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': 'typing.Union[~Checkpoint, typing.Any]', 'return': 'typing.Self'}
##### `get(self) -> 'Value'`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> 'bool'`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: 'Sequence[Update]') -> 'bool'`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Update]', 'return': "<class 'bool'>"}


## 常量
- `Checkpoint` (TypeVar): ~Checkpoint
- `Update` (TypeVar): ~Update
- `Value` (TypeVar): ~Value
###### 模块: `langgraph.channels.binop`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/binop.py`


## 类
######## 类: `BinaryOperatorAggregate`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/binop.py`

**描述**:
  Stores the result of applying a binary operator to the current value and each new value.
  
  ```python
  import operator
  
  total = Channels.BinaryOperatorAggregate(int, operator.add)
  ```

**属性**:
- `key`: member_descriptor
- `operator`: member_descriptor
- `typ`: member_descriptor
- `value`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> ~Value`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': '~Value'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> Self`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: ~Value) -> Self`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': '~Value', 'return': 'typing.Self'}
##### `get(self) -> ~Value`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> bool`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: collections.abc.Sequence[~Value]) -> bool`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Value]', 'return': "<class 'bool'>"}

###### 模块: `langgraph.channels.ephemeral_value`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/ephemeral_value.py`


## 类
######## 类: `EphemeralValue`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/ephemeral_value.py`

**描述**:
Stores the value received in the step immediately preceding, clears after.

**属性**:
- `guard`: member_descriptor
- `key`: member_descriptor
- `typ`: member_descriptor
- `value`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> 'Value'`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': '~Value'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> 'Self'`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: 'Value') -> 'Self'`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': '~Value', 'return': 'typing.Self'}
##### `get(self) -> 'Value'`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> 'bool'`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: 'Sequence[Value]') -> 'bool'`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Value]', 'return': "<class 'bool'>"}

###### 模块: `langgraph.channels.last_value`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/last_value.py`


## 类
######## 类: `LastValue`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/last_value.py`

**描述**:
Stores the last value received, can receive at most one value per step.

**属性**:
- `key`: member_descriptor
- `typ`: member_descriptor
- `value`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> 'Value'`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': '~Value'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> 'Self'`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: 'Value') -> 'Self'`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': '~Value', 'return': 'typing.Self'}
##### `get(self) -> 'Value'`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> 'bool'`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: 'Sequence[Value]') -> 'bool'`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Value]', 'return': "<class 'bool'>"}

######## 类: `LastValueAfterFinish`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/last_value.py`

**描述**:
  Stores the last value received, but only made available after finish().
  Once made available, clears the value.

**属性**:
- `finished`: member_descriptor
- `key`: member_descriptor
- `typ`: member_descriptor
- `value`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> 'tuple[Value | Any, bool] | Any'`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': 'tuple[typing.Union[~Value, typing.Any], bool] | typing.Any'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> 'Self'`
  Return a copy of the channel.
  
  By default, delegates to `checkpoint()` and `from_checkpoint()`.
  
  Subclasses can override this method with a more efficient implementation.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: 'tuple[Value | Any, bool] | Any') -> 'Self'`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': 'tuple[typing.Union[~Value, typing.Any], bool] | typing.Any', 'return': 'typing.Self'}
##### `get(self) -> 'Value'`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> 'bool'`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: 'Sequence[Value | Any]') -> 'bool'`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[typing.Union[~Value, typing.Any]]', 'return': "<class 'bool'>"}

###### 模块: `langgraph.channels.named_barrier_value`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/named_barrier_value.py`


## 类
######## 类: `NamedBarrierValue`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/named_barrier_value.py`

**描述**:
A channel that waits until all named values are received before making the value available.

**属性**:
- `key`: member_descriptor
- `names`: member_descriptor
- `seen`: member_descriptor
- `typ`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> set[~Value]`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': 'set[~Value]'}
##### `consume(self) -> bool`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> Self`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: set[~Value]) -> Self`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': 'set[~Value]', 'return': 'typing.Self'}
##### `get(self) -> ~Value`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> bool`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: collections.abc.Sequence[~Value]) -> bool`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Value]', 'return': "<class 'bool'>"}

######## 类: `NamedBarrierValueAfterFinish`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/named_barrier_value.py`

**描述**:
A channel that waits until all named values are received before making the value ready to be made available. It is only made available after finish() is called.

**属性**:
- `finished`: member_descriptor
- `key`: member_descriptor
- `names`: member_descriptor
- `seen`: member_descriptor
- `typ`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> tuple[set[~Value], bool]`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': 'tuple[set[~Value], bool]'}
##### `consume(self) -> bool`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> Self`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> bool`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: tuple[set[~Value], bool]) -> Self`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': 'tuple[set[~Value], bool]', 'return': 'typing.Self'}
##### `get(self) -> ~Value`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> bool`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: collections.abc.Sequence[~Value]) -> bool`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Value]', 'return': "<class 'bool'>"}

###### 模块: `langgraph.channels.topic`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/topic.py`


## 类
######## 类: `Topic`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/topic.py`

**描述**:
  A configurable PubSub Topic.
  
  Args:
      typ: The type of the value stored in the channel.
      accumulate: Whether to accumulate values across steps. If `False`, the channel will be emptied after each step.

**属性**:
- `accumulate`: member_descriptor
- `key`: member_descriptor
- `typ`: member_descriptor
- `values`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> 'list[Value]'`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': 'list[~Value]'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> 'Self'`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: 'list[Value]') -> 'Self'`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': 'list[~Value]', 'return': 'typing.Self'}
##### `get(self) -> 'Sequence[Value]'`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': 'collections.abc.Sequence[~Value]'}
##### `is_available(self) -> 'bool'`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: 'Sequence[Value | list[Value]]') -> 'bool'`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[typing.Union[~Value, list[~Value]]]', 'return': "<class 'bool'>"}

###### 模块: `langgraph.channels.untracked_value`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/untracked_value.py`


## 类
######## 类: `UntrackedValue`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/untracked_value.py`

**描述**:
Stores the last value received, never checkpointed.

**属性**:
- `guard`: member_descriptor
- `key`: member_descriptor
- `typ`: member_descriptor
- `value`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> 'Value | Any'`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': 'typing.Union[~Value, typing.Any]'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> 'Self'`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: 'Value') -> 'Self'`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': '~Value', 'return': 'typing.Self'}
##### `get(self) -> 'Value'`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> 'bool'`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: 'Sequence[Value]') -> 'bool'`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Value]', 'return': "<class 'bool'>"}


## 类
###### 类: `AnyValue`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/any_value.py`

**描述**:
  Stores the last value received, assumes that if multiple values are
  received, they are all equal.

**属性**:
- `key`: member_descriptor
- `typ`: member_descriptor
- `value`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> 'Value'`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': '~Value'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> 'Self'`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: 'Value') -> 'Self'`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': '~Value', 'return': 'typing.Self'}
##### `get(self) -> 'Value'`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> 'bool'`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: 'Sequence[Value]') -> 'bool'`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Value]', 'return': "<class 'bool'>"}

###### 类: `BaseChannel`(Generic, ABC)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/base.py`

**描述**:
Base class for all channels.

**属性**:
- `key`: member_descriptor
- `typ`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> 'Checkpoint | Any'`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': 'typing.Union[~Checkpoint, typing.Any]'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> 'Self'`
  Return a copy of the channel.
  
  By default, delegates to `checkpoint()` and `from_checkpoint()`.
  
  Subclasses can override this method with a more efficient implementation.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: 'Checkpoint | Any') -> 'Self'`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': 'typing.Union[~Checkpoint, typing.Any]', 'return': 'typing.Self'}
##### `get(self) -> 'Value'`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> 'bool'`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: 'Sequence[Update]') -> 'bool'`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Update]', 'return': "<class 'bool'>"}

###### 类: `BinaryOperatorAggregate`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/binop.py`

**描述**:
  Stores the result of applying a binary operator to the current value and each new value.
  
  ```python
  import operator
  
  total = Channels.BinaryOperatorAggregate(int, operator.add)
  ```

**属性**:
- `key`: member_descriptor
- `operator`: member_descriptor
- `typ`: member_descriptor
- `value`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> ~Value`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': '~Value'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> Self`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: ~Value) -> Self`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': '~Value', 'return': 'typing.Self'}
##### `get(self) -> ~Value`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> bool`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: collections.abc.Sequence[~Value]) -> bool`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Value]', 'return': "<class 'bool'>"}

###### 类: `EphemeralValue`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/ephemeral_value.py`

**描述**:
Stores the value received in the step immediately preceding, clears after.

**属性**:
- `guard`: member_descriptor
- `key`: member_descriptor
- `typ`: member_descriptor
- `value`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> 'Value'`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': '~Value'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> 'Self'`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: 'Value') -> 'Self'`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': '~Value', 'return': 'typing.Self'}
##### `get(self) -> 'Value'`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> 'bool'`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: 'Sequence[Value]') -> 'bool'`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Value]', 'return': "<class 'bool'>"}

###### 类: `LastValue`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/last_value.py`

**描述**:
Stores the last value received, can receive at most one value per step.

**属性**:
- `key`: member_descriptor
- `typ`: member_descriptor
- `value`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> 'Value'`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': '~Value'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> 'Self'`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: 'Value') -> 'Self'`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': '~Value', 'return': 'typing.Self'}
##### `get(self) -> 'Value'`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> 'bool'`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: 'Sequence[Value]') -> 'bool'`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Value]', 'return': "<class 'bool'>"}

###### 类: `LastValueAfterFinish`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/last_value.py`

**描述**:
  Stores the last value received, but only made available after finish().
  Once made available, clears the value.

**属性**:
- `finished`: member_descriptor
- `key`: member_descriptor
- `typ`: member_descriptor
- `value`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> 'tuple[Value | Any, bool] | Any'`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': 'tuple[typing.Union[~Value, typing.Any], bool] | typing.Any'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> 'Self'`
  Return a copy of the channel.
  
  By default, delegates to `checkpoint()` and `from_checkpoint()`.
  
  Subclasses can override this method with a more efficient implementation.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: 'tuple[Value | Any, bool] | Any') -> 'Self'`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': 'tuple[typing.Union[~Value, typing.Any], bool] | typing.Any', 'return': 'typing.Self'}
##### `get(self) -> 'Value'`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> 'bool'`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: 'Sequence[Value | Any]') -> 'bool'`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[typing.Union[~Value, typing.Any]]', 'return': "<class 'bool'>"}

###### 类: `NamedBarrierValue`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/named_barrier_value.py`

**描述**:
A channel that waits until all named values are received before making the value available.

**属性**:
- `key`: member_descriptor
- `names`: member_descriptor
- `seen`: member_descriptor
- `typ`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> set[~Value]`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': 'set[~Value]'}
##### `consume(self) -> bool`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> Self`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: set[~Value]) -> Self`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': 'set[~Value]', 'return': 'typing.Self'}
##### `get(self) -> ~Value`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> bool`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: collections.abc.Sequence[~Value]) -> bool`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Value]', 'return': "<class 'bool'>"}

###### 类: `NamedBarrierValueAfterFinish`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/named_barrier_value.py`

**描述**:
A channel that waits until all named values are received before making the value ready to be made available. It is only made available after finish() is called.

**属性**:
- `finished`: member_descriptor
- `key`: member_descriptor
- `names`: member_descriptor
- `seen`: member_descriptor
- `typ`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> tuple[set[~Value], bool]`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': 'tuple[set[~Value], bool]'}
##### `consume(self) -> bool`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> Self`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> bool`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: tuple[set[~Value], bool]) -> Self`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': 'tuple[set[~Value], bool]', 'return': 'typing.Self'}
##### `get(self) -> ~Value`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> bool`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: collections.abc.Sequence[~Value]) -> bool`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Value]', 'return': "<class 'bool'>"}

###### 类: `Topic`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/topic.py`

**描述**:
  A configurable PubSub Topic.
  
  Args:
      typ: The type of the value stored in the channel.
      accumulate: Whether to accumulate values across steps. If `False`, the channel will be emptied after each step.

**属性**:
- `accumulate`: member_descriptor
- `key`: member_descriptor
- `typ`: member_descriptor
- `values`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> 'list[Value]'`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': 'list[~Value]'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> 'Self'`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: 'list[Value]') -> 'Self'`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': 'list[~Value]', 'return': 'typing.Self'}
##### `get(self) -> 'Sequence[Value]'`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': 'collections.abc.Sequence[~Value]'}
##### `is_available(self) -> 'bool'`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: 'Sequence[Value | list[Value]]') -> 'bool'`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[typing.Union[~Value, list[~Value]]]', 'return': "<class 'bool'>"}

###### 类: `UntrackedValue`(BaseChannel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/channels/untracked_value.py`

**描述**:
Stores the last value received, never checkpointed.

**属性**:
- `guard`: member_descriptor
- `key`: member_descriptor
- `typ`: member_descriptor
- `value`: member_descriptor

**特性 (Properties)**:
- `UpdateType` - The type of the update received by the channel.
- `ValueType` - The type of the value stored in the channel.

**方法**:
##### `checkpoint(self) -> 'Value | Any'`
  Return a serializable representation of the channel's current state.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet),
  or doesn't support checkpoints.
*类型提示*: {'return': 'typing.Union[~Value, typing.Any]'}
##### `consume(self) -> 'bool'`
  Notify the channel that a subscribed task ran.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing the value from being consumed again.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `copy(self) -> 'Self'`
Return a copy of the channel.
*类型提示*: {'return': 'typing.Self'}
##### `finish(self) -> 'bool'`
  Notify the channel that the Pregel run is finishing.
  
  By default, no-op.
  
  A channel can use this method to modify its state, preventing finish.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'return': "<class 'bool'>"}
##### `from_checkpoint(self, checkpoint: 'Value') -> 'Self'`
  Return a new identical channel, optionally initialized from a checkpoint.
  
  If the checkpoint contains complex data structures, they should be copied.
*类型提示*: {'checkpoint': '~Value', 'return': 'typing.Self'}
##### `get(self) -> 'Value'`
  Return the current value of the channel.
  
  Raises `EmptyChannelError` if the channel is empty (never updated yet).
*类型提示*: {'return': '~Value'}
##### `is_available(self) -> 'bool'`
  Return `True` if the channel is available (not empty), `False` otherwise.
  
  Subclasses should override this method to provide a more efficient
  implementation than calling `get()` and catching `EmptyChannelError`.
*类型提示*: {'return': "<class 'bool'>"}
##### `update(self, values: 'Sequence[Value]') -> 'bool'`
  Update the channel's value with the given sequence of updates.
  The order of the updates in the sequence is arbitrary.
  This method is called by Pregel for all channels at the end of each step.
  
  If there are no updates, it is called with an empty sequence.
  
  Raises `InvalidUpdateError` if the sequence of updates is invalid.
  
  Returns `True` if the channel was updated, `False` otherwise.
*类型提示*: {'values': 'collections.abc.Sequence[~Value]', 'return': "<class 'bool'>"}

#### 模块: `langgraph.checkpoint`


## 子模块
###### 模块: `langgraph.checkpoint.base`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/base/__init__.py`


## 类
######## 类: `BaseCheckpointSaver`(Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/base/__init__.py`

**描述**:
  Base class for creating a graph checkpointer.
  
  Checkpointers allow LangGraph agents to persist their state
  within and across multiple interactions.
  
  Attributes:
      serde (SerializerProtocol): Serializer for encoding/decoding checkpoints.
  
  Note:
      When creating a custom checkpoint saver, consider implementing async
      versions to avoid blocking the main thread.

**属性**:
- `serde`: JsonPlusSerializer

**特性 (Properties)**:
- `config_specs` -   Define the configuration options for the checkpoint saver.
  
          Returns:
              list: List of configuration field specs.

**方法**:
##### `adelete_thread(self, thread_id: 'str') -> 'None'`
  Delete all checkpoints and writes associated with a specific thread ID.
  
  Args:
      thread_id: The thread ID whose checkpoints should be deleted.
*类型提示*: {'thread_id': "<class 'str'>", 'return': "<class 'NoneType'>"}
##### `aget(self, config: 'RunnableConfig') -> 'Checkpoint | None'`
  Asynchronously fetch a checkpoint using the given configuration.
  
  Args:
      config: Configuration specifying which checkpoint to retrieve.
  
  Returns:
      The requested checkpoint, or `None` if not found.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'return': 'langgraph.checkpoint.base.Checkpoint | None'}
##### `aget_tuple(self, config: 'RunnableConfig') -> 'CheckpointTuple | None'`
  Asynchronously fetch a checkpoint tuple using the given configuration.
  
  Args:
      config: Configuration specifying which checkpoint to retrieve.
  
  Returns:
      The requested checkpoint tuple, or `None` if not found.
  
  Raises:
      NotImplementedError: Implement this method in your custom checkpoint saver.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'return': 'langgraph.checkpoint.base.CheckpointTuple | None'}
##### `alist(self, config: 'RunnableConfig | None', *, filter: 'dict[str, Any] | None' = None, before: 'RunnableConfig | None' = None, limit: 'int | None' = None) -> 'AsyncIterator[CheckpointTuple]'`
  Asynchronously list checkpoints that match the given criteria.
  
  Args:
      config: Base configuration for filtering checkpoints.
      filter: Additional filtering criteria for metadata.
      before: List checkpoints created before this configuration.
      limit: Maximum number of checkpoints to return.
  
  Returns:
      Async iterator of matching checkpoint tuples.
  
  Raises:
      NotImplementedError: Implement this method in your custom checkpoint saver.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'filter': 'dict[str, typing.Any] | None', 'before': 'langchain_core.runnables.config.RunnableConfig | None', 'limit': 'int | None', 'return': 'collections.abc.AsyncIterator[langgraph.checkpoint.base.CheckpointTuple]'}
##### `aput(self, config: 'RunnableConfig', checkpoint: 'Checkpoint', metadata: 'CheckpointMetadata', new_versions: 'ChannelVersions') -> 'RunnableConfig'`
  Asynchronously store a checkpoint with its configuration and metadata.
  
  Args:
      config: Configuration for the checkpoint.
      checkpoint: The checkpoint to store.
      metadata: Additional metadata for the checkpoint.
      new_versions: New channel versions as of this write.
  
  Returns:
      RunnableConfig: Updated configuration after storing the checkpoint.
  
  Raises:
      NotImplementedError: Implement this method in your custom checkpoint saver.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'checkpoint': "<class 'langgraph.checkpoint.base.Checkpoint'>", 'metadata': "<class 'langgraph.checkpoint.base.CheckpointMetadata'>", 'new_versions': 'dict[str, str | int | float]', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `aput_writes(self, config: 'RunnableConfig', writes: 'Sequence[tuple[str, Any]]', task_id: 'str', task_path: 'str' = '') -> 'None'`
  Asynchronously store intermediate writes linked to a checkpoint.
  
  Args:
      config: Configuration of the related checkpoint.
      writes: List of writes to store.
      task_id: Identifier for the task creating the writes.
      task_path: Path of the task creating the writes.
  
  Raises:
      NotImplementedError: Implement this method in your custom checkpoint saver.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'writes': 'collections.abc.Sequence[tuple[str, typing.Any]]', 'task_id': "<class 'str'>", 'task_path': "<class 'str'>", 'return': "<class 'NoneType'>"}
##### `delete_thread(self, thread_id: 'str') -> 'None'`
  Delete all checkpoints and writes associated with a specific thread ID.
  
  Args:
      thread_id: The thread ID whose checkpoints should be deleted.
*类型提示*: {'thread_id': "<class 'str'>", 'return': "<class 'NoneType'>"}
##### `get(self, config: 'RunnableConfig') -> 'Checkpoint | None'`
  Fetch a checkpoint using the given configuration.
  
  Args:
      config: Configuration specifying which checkpoint to retrieve.
  
  Returns:
      The requested checkpoint, or `None` if not found.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'return': 'langgraph.checkpoint.base.Checkpoint | None'}
##### `get_next_version(self, current: 'V | None', channel: 'None') -> 'V'`
  Generate the next version ID for a channel.
  
  Default is to use integer versions, incrementing by `1`.
  
  If you override, you can use `str`/`int`/`float` versions, as long as they are monotonically increasing.
  
  Args:
      current: The current version identifier (`int`, `float`, or `str`).
      channel: Deprecated argument, kept for backwards compatibility.
  
  Returns:
      V: The next version identifier, which must be increasing.
*类型提示*: {'current': 'typing.Optional[~V]', 'channel': "<class 'NoneType'>", 'return': '~V'}
##### `get_tuple(self, config: 'RunnableConfig') -> 'CheckpointTuple | None'`
  Fetch a checkpoint tuple using the given configuration.
  
  Args:
      config: Configuration specifying which checkpoint to retrieve.
  
  Returns:
      The requested checkpoint tuple, or `None` if not found.
  
  Raises:
      NotImplementedError: Implement this method in your custom checkpoint saver.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'return': 'langgraph.checkpoint.base.CheckpointTuple | None'}
##### `list(self, config: 'RunnableConfig | None', *, filter: 'dict[str, Any] | None' = None, before: 'RunnableConfig | None' = None, limit: 'int | None' = None) -> 'Iterator[CheckpointTuple]'`
  List checkpoints that match the given criteria.
  
  Args:
      config: Base configuration for filtering checkpoints.
      filter: Additional filtering criteria.
      before: List checkpoints created before this configuration.
      limit: Maximum number of checkpoints to return.
  
  Returns:
      Iterator of matching checkpoint tuples.
  
  Raises:
      NotImplementedError: Implement this method in your custom checkpoint saver.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'filter': 'dict[str, typing.Any] | None', 'before': 'langchain_core.runnables.config.RunnableConfig | None', 'limit': 'int | None', 'return': 'collections.abc.Iterator[langgraph.checkpoint.base.CheckpointTuple]'}
##### `put(self, config: 'RunnableConfig', checkpoint: 'Checkpoint', metadata: 'CheckpointMetadata', new_versions: 'ChannelVersions') -> 'RunnableConfig'`
  Store a checkpoint with its configuration and metadata.
  
  Args:
      config: Configuration for the checkpoint.
      checkpoint: The checkpoint to store.
      metadata: Additional metadata for the checkpoint.
      new_versions: New channel versions as of this write.
  
  Returns:
      RunnableConfig: Updated configuration after storing the checkpoint.
  
  Raises:
      NotImplementedError: Implement this method in your custom checkpoint saver.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'checkpoint': "<class 'langgraph.checkpoint.base.Checkpoint'>", 'metadata': "<class 'langgraph.checkpoint.base.CheckpointMetadata'>", 'new_versions': 'dict[str, str | int | float]', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `put_writes(self, config: 'RunnableConfig', writes: 'Sequence[tuple[str, Any]]', task_id: 'str', task_path: 'str' = '') -> 'None'`
  Store intermediate writes linked to a checkpoint.
  
  Args:
      config: Configuration of the related checkpoint.
      writes: List of writes to store.
      task_id: Identifier for the task creating the writes.
      task_path: Path of the task creating the writes.
  
  Raises:
      NotImplementedError: Implement this method in your custom checkpoint saver.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'writes': 'collections.abc.Sequence[tuple[str, typing.Any]]', 'task_id': "<class 'str'>", 'task_path': "<class 'str'>", 'return': "<class 'NoneType'>"}

######## 类: `Checkpoint`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/base/__init__.py`

**描述**:
State snapshot at a given point in time.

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

######## 类: `CheckpointMetadata`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/base/__init__.py`

**描述**:
Metadata associated with a checkpoint.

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

######## 类: `CheckpointTuple`(tuple)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/base/__init__.py`

**描述**:
A tuple containing a checkpoint and its associated data.

**属性**:
- `checkpoint`: _tuplegetter
- `config`: _tuplegetter
- `count`: method_descriptor
- `index`: method_descriptor
- `metadata`: _tuplegetter
- `parent_config`: _tuplegetter
- `pending_writes`: _tuplegetter

######## 类: `EmptyChannelError`(Exception)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/base/__init__.py`

**描述**:
  Raised when attempting to get the value of a channel that hasn't been updated
  for the first time yet.

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor


## 函数
######## 函数: `copy_checkpoint`
**签名**: `copy_checkpoint(checkpoint: 'Checkpoint') -> 'Checkpoint'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/base/__init__.py`

**类型提示**:
- `checkpoint`: <class 'langgraph.checkpoint.base.Checkpoint'>
- `return`: <class 'langgraph.checkpoint.base.Checkpoint'>

######## 函数: `create_checkpoint`
**签名**: `create_checkpoint(checkpoint: 'Checkpoint', channels: 'Mapping[str, ChannelProtocol] | None', step: 'int', *, id: 'str | None' = None) -> 'Checkpoint'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/base/__init__.py`

**描述**:
Create a checkpoint for the given channels.

**类型提示**:
- `checkpoint`: <class 'langgraph.checkpoint.base.Checkpoint'>
- `channels`: collections.abc.Mapping[str, langgraph.checkpoint.serde.types.ChannelProtocol] | None
- `step`: <class 'int'>
- `id`: str | None
- `return`: <class 'langgraph.checkpoint.base.Checkpoint'>

######## 函数: `empty_checkpoint`
**签名**: `empty_checkpoint() -> 'Checkpoint'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/base/__init__.py`

**类型提示**:
- `return`: <class 'langgraph.checkpoint.base.Checkpoint'>

######## 函数: `get_checkpoint_id`
**签名**: `get_checkpoint_id(config: 'RunnableConfig') -> 'str | None'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/base/__init__.py`

**描述**:
Get checkpoint ID.

**类型提示**:
- `config`: <class 'langchain_core.runnables.config.RunnableConfig'>
- `return`: str | None

######## 函数: `get_checkpoint_metadata`
**签名**: `get_checkpoint_metadata(config: 'RunnableConfig', metadata: 'CheckpointMetadata') -> 'CheckpointMetadata'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/base/__init__.py`

**描述**:
Get checkpoint metadata in a backwards-compatible manner.

**类型提示**:
- `config`: <class 'langchain_core.runnables.config.RunnableConfig'>
- `metadata`: <class 'langgraph.checkpoint.base.CheckpointMetadata'>
- `return`: <class 'langgraph.checkpoint.base.CheckpointMetadata'>

######## 函数: `get_serializable_checkpoint_metadata`
**签名**: `get_serializable_checkpoint_metadata(config: 'RunnableConfig', metadata: 'CheckpointMetadata') -> 'CheckpointMetadata'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/base/__init__.py`

**描述**:
Get checkpoint metadata in a backwards-compatible manner.

**类型提示**:
- `config`: <class 'langchain_core.runnables.config.RunnableConfig'>
- `metadata`: <class 'langgraph.checkpoint.base.CheckpointMetadata'>
- `return`: <class 'langgraph.checkpoint.base.CheckpointMetadata'>

######## 函数: `uuid6`
**签名**: `uuid6(node: 'int | None' = None, clock_seq: 'int | None' = None) -> 'UUID'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/base/id.py`

**描述**:
  UUID version 6 is a field-compatible version of UUIDv1, reordered for
  improved DB locality. It is expected that UUIDv6 will primarily be
  used in contexts where there are existing v1 UUIDs. Systems that do
  not involve legacy UUIDv1 SHOULD consider using UUIDv7 instead.
  
  If 'node' is not given, a random 48-bit number is chosen.
  
  If 'clock_seq' is given, it is used as the sequence number;
  otherwise a random 14-bit sequence number is chosen.

**类型提示**:
- `node`: int | None
- `clock_seq`: int | None
- `return`: <class 'langgraph.checkpoint.base.id.UUID'>


## 常量
- `V` (TypeVar): ~V
###### 模块: `langgraph.checkpoint.memory`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/memory/__init__.py`


## 类
######## 类: `InMemorySaver`(BaseCheckpointSaver, AbstractContextManager, AbstractAsyncContextManager)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/memory/__init__.py`

**描述**:
  An in-memory checkpoint saver.
  
  This checkpoint saver stores checkpoints in memory using a `defaultdict`.
  
  Note:
      Only use `InMemorySaver` for debugging or testing purposes.
      For production use cases we recommend installing [langgraph-checkpoint-postgres](https://pypi.org/project/langgraph-checkpoint-postgres/) and using `PostgresSaver` / `AsyncPostgresSaver`.
  
      If you are using LangSmith Deployment, no checkpointer needs to be specified. The correct managed checkpointer will be used automatically.
  
  Args:
      serde: The serializer to use for serializing and deserializing checkpoints.
  
  Example:
      ```python
      import asyncio
  
      from langgraph.checkpoint.memory import InMemorySaver
      from langgraph.graph import StateGraph
  
      builder = StateGraph(int)
      builder.add_node("add_one", lambda x: x + 1)
      builder.set_entry_point("add_one")
      builder.set_finish_point("add_one")
  
      memory = InMemorySaver()
      graph = builder.compile(checkpointer=memory)
      coro = graph.ainvoke(1, {"configurable": {"thread_id": "thread-1"}})
      asyncio.run(coro)  # Output: 2
      ```

**属性**:
- `serde`: JsonPlusSerializer

**特性 (Properties)**:
- `config_specs` -   Define the configuration options for the checkpoint saver.
  
          Returns:
              list: List of configuration field specs.

**方法**:
##### `adelete_thread(self, thread_id: 'str') -> 'None'`
  Delete all checkpoints and writes associated with a thread ID.
  
  Args:
      thread_id: The thread ID to delete.
  
  Returns:
      None
*类型提示*: {'thread_id': "<class 'str'>", 'return': "<class 'NoneType'>"}
##### `aget(self, config: 'RunnableConfig') -> 'Checkpoint | None'`
  Asynchronously fetch a checkpoint using the given configuration.
  
  Args:
      config: Configuration specifying which checkpoint to retrieve.
  
  Returns:
      The requested checkpoint, or `None` if not found.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'return': 'langgraph.checkpoint.base.Checkpoint | None'}
##### `aget_tuple(self, config: 'RunnableConfig') -> 'CheckpointTuple | None'`
  Asynchronous version of `get_tuple`.
  
  This method is an asynchronous wrapper around `get_tuple` that runs the synchronous
  method in a separate thread using asyncio.
  
  Args:
      config: The config to use for retrieving the checkpoint.
  
  Returns:
      The retrieved checkpoint tuple, or None if no matching checkpoint was found.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'return': 'langgraph.checkpoint.base.CheckpointTuple | None'}
##### `alist(self, config: 'RunnableConfig | None', *, filter: 'dict[str, Any] | None' = None, before: 'RunnableConfig | None' = None, limit: 'int | None' = None) -> 'AsyncIterator[CheckpointTuple]'`
  Asynchronous version of `list`.
  
  This method is an asynchronous wrapper around `list` that runs the synchronous
  method in a separate thread using asyncio.
  
  Args:
      config: The config to use for listing the checkpoints.
  
  Yields:
      An asynchronous iterator of checkpoint tuples.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'filter': 'dict[str, typing.Any] | None', 'before': 'langchain_core.runnables.config.RunnableConfig | None', 'limit': 'int | None', 'return': 'collections.abc.AsyncIterator[langgraph.checkpoint.base.CheckpointTuple]'}
##### `aput(self, config: 'RunnableConfig', checkpoint: 'Checkpoint', metadata: 'CheckpointMetadata', new_versions: 'ChannelVersions') -> 'RunnableConfig'`
  Asynchronous version of `put`.
  
  Args:
      config: The config to associate with the checkpoint.
      checkpoint: The checkpoint to save.
      metadata: Additional metadata to save with the checkpoint.
      new_versions: New versions as of this write
  
  Returns:
      RunnableConfig: The updated config containing the saved checkpoint's timestamp.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'checkpoint': "<class 'langgraph.checkpoint.base.Checkpoint'>", 'metadata': "<class 'langgraph.checkpoint.base.CheckpointMetadata'>", 'new_versions': 'dict[str, str | int | float]', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `aput_writes(self, config: 'RunnableConfig', writes: 'Sequence[tuple[str, Any]]', task_id: 'str', task_path: 'str' = '') -> 'None'`
  Asynchronous version of `put_writes`.
  
  This method is an asynchronous wrapper around `put_writes` that runs the synchronous
  method in a separate thread using asyncio.
  
  Args:
      config: The config to associate with the writes.
      writes: The writes to save, each as a (channel, value) pair.
      task_id: Identifier for the task creating the writes.
      task_path: Path of the task creating the writes.
  
  Returns:
      None
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'writes': 'collections.abc.Sequence[tuple[str, typing.Any]]', 'task_id': "<class 'str'>", 'task_path': "<class 'str'>", 'return': "<class 'NoneType'>"}
##### `delete_thread(self, thread_id: 'str') -> 'None'`
  Delete all checkpoints and writes associated with a thread ID.
  
  Args:
      thread_id: The thread ID to delete.
  
  Returns:
      None
*类型提示*: {'thread_id': "<class 'str'>", 'return': "<class 'NoneType'>"}
##### `get(self, config: 'RunnableConfig') -> 'Checkpoint | None'`
  Fetch a checkpoint using the given configuration.
  
  Args:
      config: Configuration specifying which checkpoint to retrieve.
  
  Returns:
      The requested checkpoint, or `None` if not found.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'return': 'langgraph.checkpoint.base.Checkpoint | None'}
##### `get_next_version(self, current: 'str | None', channel: 'None') -> 'str'`
  Generate the next version ID for a channel.
  
  Default is to use integer versions, incrementing by `1`.
  
  If you override, you can use `str`/`int`/`float` versions, as long as they are monotonically increasing.
  
  Args:
      current: The current version identifier (`int`, `float`, or `str`).
      channel: Deprecated argument, kept for backwards compatibility.
  
  Returns:
      V: The next version identifier, which must be increasing.
*类型提示*: {'current': 'str | None', 'channel': "<class 'NoneType'>", 'return': "<class 'str'>"}
##### `get_tuple(self, config: 'RunnableConfig') -> 'CheckpointTuple | None'`
  Get a checkpoint tuple from the in-memory storage.
  
  This method retrieves a checkpoint tuple from the in-memory storage based on the
  provided config. If the config contains a `checkpoint_id` key, the checkpoint with
  the matching thread ID and timestamp is retrieved. Otherwise, the latest checkpoint
  for the given thread ID is retrieved.
  
  Args:
      config: The config to use for retrieving the checkpoint.
  
  Returns:
      The retrieved checkpoint tuple, or None if no matching checkpoint was found.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'return': 'langgraph.checkpoint.base.CheckpointTuple | None'}
##### `list(self, config: 'RunnableConfig | None', *, filter: 'dict[str, Any] | None' = None, before: 'RunnableConfig | None' = None, limit: 'int | None' = None) -> 'Iterator[CheckpointTuple]'`
  List checkpoints from the in-memory storage.
  
  This method retrieves a list of checkpoint tuples from the in-memory storage based
  on the provided criteria.
  
  Args:
      config: Base configuration for filtering checkpoints.
      filter: Additional filtering criteria for metadata.
      before: List checkpoints created before this configuration.
      limit: Maximum number of checkpoints to return.
  
  Yields:
      An iterator of matching checkpoint tuples.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'filter': 'dict[str, typing.Any] | None', 'before': 'langchain_core.runnables.config.RunnableConfig | None', 'limit': 'int | None', 'return': 'collections.abc.Iterator[langgraph.checkpoint.base.CheckpointTuple]'}
##### `put(self, config: 'RunnableConfig', checkpoint: 'Checkpoint', metadata: 'CheckpointMetadata', new_versions: 'ChannelVersions') -> 'RunnableConfig'`
  Save a checkpoint to the in-memory storage.
  
  This method saves a checkpoint to the in-memory storage. The checkpoint is associated
  with the provided config.
  
  Args:
      config: The config to associate with the checkpoint.
      checkpoint: The checkpoint to save.
      metadata: Additional metadata to save with the checkpoint.
      new_versions: New versions as of this write
  
  Returns:
      RunnableConfig: The updated config containing the saved checkpoint's timestamp.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'checkpoint': "<class 'langgraph.checkpoint.base.Checkpoint'>", 'metadata': "<class 'langgraph.checkpoint.base.CheckpointMetadata'>", 'new_versions': 'dict[str, str | int | float]', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `put_writes(self, config: 'RunnableConfig', writes: 'Sequence[tuple[str, Any]]', task_id: 'str', task_path: 'str' = '') -> 'None'`
  Save a list of writes to the in-memory storage.
  
  This method saves a list of writes to the in-memory storage. The writes are associated
  with the provided config.
  
  Args:
      config: The config to associate with the writes.
      writes: The writes to save.
      task_id: Identifier for the task creating the writes.
      task_path: Path of the task creating the writes.
  
  Returns:
      RunnableConfig: The updated config containing the saved writes' timestamp.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'writes': 'collections.abc.Sequence[tuple[str, typing.Any]]', 'task_id': "<class 'str'>", 'task_path': "<class 'str'>", 'return': "<class 'NoneType'>"}

######## 类: `MemorySaver`(BaseCheckpointSaver, AbstractContextManager, AbstractAsyncContextManager)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/memory/__init__.py`

**描述**:
  An in-memory checkpoint saver.
  
  This checkpoint saver stores checkpoints in memory using a `defaultdict`.
  
  Note:
      Only use `InMemorySaver` for debugging or testing purposes.
      For production use cases we recommend installing [langgraph-checkpoint-postgres](https://pypi.org/project/langgraph-checkpoint-postgres/) and using `PostgresSaver` / `AsyncPostgresSaver`.
  
      If you are using LangSmith Deployment, no checkpointer needs to be specified. The correct managed checkpointer will be used automatically.
  
  Args:
      serde: The serializer to use for serializing and deserializing checkpoints.
  
  Example:
      ```python
      import asyncio
  
      from langgraph.checkpoint.memory import InMemorySaver
      from langgraph.graph import StateGraph
  
      builder = StateGraph(int)
      builder.add_node("add_one", lambda x: x + 1)
      builder.set_entry_point("add_one")
      builder.set_finish_point("add_one")
  
      memory = InMemorySaver()
      graph = builder.compile(checkpointer=memory)
      coro = graph.ainvoke(1, {"configurable": {"thread_id": "thread-1"}})
      asyncio.run(coro)  # Output: 2
      ```

**属性**:
- `serde`: JsonPlusSerializer

**特性 (Properties)**:
- `config_specs` -   Define the configuration options for the checkpoint saver.
  
          Returns:
              list: List of configuration field specs.

**方法**:
##### `adelete_thread(self, thread_id: 'str') -> 'None'`
  Delete all checkpoints and writes associated with a thread ID.
  
  Args:
      thread_id: The thread ID to delete.
  
  Returns:
      None
*类型提示*: {'thread_id': "<class 'str'>", 'return': "<class 'NoneType'>"}
##### `aget(self, config: 'RunnableConfig') -> 'Checkpoint | None'`
  Asynchronously fetch a checkpoint using the given configuration.
  
  Args:
      config: Configuration specifying which checkpoint to retrieve.
  
  Returns:
      The requested checkpoint, or `None` if not found.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'return': 'langgraph.checkpoint.base.Checkpoint | None'}
##### `aget_tuple(self, config: 'RunnableConfig') -> 'CheckpointTuple | None'`
  Asynchronous version of `get_tuple`.
  
  This method is an asynchronous wrapper around `get_tuple` that runs the synchronous
  method in a separate thread using asyncio.
  
  Args:
      config: The config to use for retrieving the checkpoint.
  
  Returns:
      The retrieved checkpoint tuple, or None if no matching checkpoint was found.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'return': 'langgraph.checkpoint.base.CheckpointTuple | None'}
##### `alist(self, config: 'RunnableConfig | None', *, filter: 'dict[str, Any] | None' = None, before: 'RunnableConfig | None' = None, limit: 'int | None' = None) -> 'AsyncIterator[CheckpointTuple]'`
  Asynchronous version of `list`.
  
  This method is an asynchronous wrapper around `list` that runs the synchronous
  method in a separate thread using asyncio.
  
  Args:
      config: The config to use for listing the checkpoints.
  
  Yields:
      An asynchronous iterator of checkpoint tuples.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'filter': 'dict[str, typing.Any] | None', 'before': 'langchain_core.runnables.config.RunnableConfig | None', 'limit': 'int | None', 'return': 'collections.abc.AsyncIterator[langgraph.checkpoint.base.CheckpointTuple]'}
##### `aput(self, config: 'RunnableConfig', checkpoint: 'Checkpoint', metadata: 'CheckpointMetadata', new_versions: 'ChannelVersions') -> 'RunnableConfig'`
  Asynchronous version of `put`.
  
  Args:
      config: The config to associate with the checkpoint.
      checkpoint: The checkpoint to save.
      metadata: Additional metadata to save with the checkpoint.
      new_versions: New versions as of this write
  
  Returns:
      RunnableConfig: The updated config containing the saved checkpoint's timestamp.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'checkpoint': "<class 'langgraph.checkpoint.base.Checkpoint'>", 'metadata': "<class 'langgraph.checkpoint.base.CheckpointMetadata'>", 'new_versions': 'dict[str, str | int | float]', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `aput_writes(self, config: 'RunnableConfig', writes: 'Sequence[tuple[str, Any]]', task_id: 'str', task_path: 'str' = '') -> 'None'`
  Asynchronous version of `put_writes`.
  
  This method is an asynchronous wrapper around `put_writes` that runs the synchronous
  method in a separate thread using asyncio.
  
  Args:
      config: The config to associate with the writes.
      writes: The writes to save, each as a (channel, value) pair.
      task_id: Identifier for the task creating the writes.
      task_path: Path of the task creating the writes.
  
  Returns:
      None
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'writes': 'collections.abc.Sequence[tuple[str, typing.Any]]', 'task_id': "<class 'str'>", 'task_path': "<class 'str'>", 'return': "<class 'NoneType'>"}
##### `delete_thread(self, thread_id: 'str') -> 'None'`
  Delete all checkpoints and writes associated with a thread ID.
  
  Args:
      thread_id: The thread ID to delete.
  
  Returns:
      None
*类型提示*: {'thread_id': "<class 'str'>", 'return': "<class 'NoneType'>"}
##### `get(self, config: 'RunnableConfig') -> 'Checkpoint | None'`
  Fetch a checkpoint using the given configuration.
  
  Args:
      config: Configuration specifying which checkpoint to retrieve.
  
  Returns:
      The requested checkpoint, or `None` if not found.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'return': 'langgraph.checkpoint.base.Checkpoint | None'}
##### `get_next_version(self, current: 'str | None', channel: 'None') -> 'str'`
  Generate the next version ID for a channel.
  
  Default is to use integer versions, incrementing by `1`.
  
  If you override, you can use `str`/`int`/`float` versions, as long as they are monotonically increasing.
  
  Args:
      current: The current version identifier (`int`, `float`, or `str`).
      channel: Deprecated argument, kept for backwards compatibility.
  
  Returns:
      V: The next version identifier, which must be increasing.
*类型提示*: {'current': 'str | None', 'channel': "<class 'NoneType'>", 'return': "<class 'str'>"}
##### `get_tuple(self, config: 'RunnableConfig') -> 'CheckpointTuple | None'`
  Get a checkpoint tuple from the in-memory storage.
  
  This method retrieves a checkpoint tuple from the in-memory storage based on the
  provided config. If the config contains a `checkpoint_id` key, the checkpoint with
  the matching thread ID and timestamp is retrieved. Otherwise, the latest checkpoint
  for the given thread ID is retrieved.
  
  Args:
      config: The config to use for retrieving the checkpoint.
  
  Returns:
      The retrieved checkpoint tuple, or None if no matching checkpoint was found.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'return': 'langgraph.checkpoint.base.CheckpointTuple | None'}
##### `list(self, config: 'RunnableConfig | None', *, filter: 'dict[str, Any] | None' = None, before: 'RunnableConfig | None' = None, limit: 'int | None' = None) -> 'Iterator[CheckpointTuple]'`
  List checkpoints from the in-memory storage.
  
  This method retrieves a list of checkpoint tuples from the in-memory storage based
  on the provided criteria.
  
  Args:
      config: Base configuration for filtering checkpoints.
      filter: Additional filtering criteria for metadata.
      before: List checkpoints created before this configuration.
      limit: Maximum number of checkpoints to return.
  
  Yields:
      An iterator of matching checkpoint tuples.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'filter': 'dict[str, typing.Any] | None', 'before': 'langchain_core.runnables.config.RunnableConfig | None', 'limit': 'int | None', 'return': 'collections.abc.Iterator[langgraph.checkpoint.base.CheckpointTuple]'}
##### `put(self, config: 'RunnableConfig', checkpoint: 'Checkpoint', metadata: 'CheckpointMetadata', new_versions: 'ChannelVersions') -> 'RunnableConfig'`
  Save a checkpoint to the in-memory storage.
  
  This method saves a checkpoint to the in-memory storage. The checkpoint is associated
  with the provided config.
  
  Args:
      config: The config to associate with the checkpoint.
      checkpoint: The checkpoint to save.
      metadata: Additional metadata to save with the checkpoint.
      new_versions: New versions as of this write
  
  Returns:
      RunnableConfig: The updated config containing the saved checkpoint's timestamp.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'checkpoint': "<class 'langgraph.checkpoint.base.Checkpoint'>", 'metadata': "<class 'langgraph.checkpoint.base.CheckpointMetadata'>", 'new_versions': 'dict[str, str | int | float]', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `put_writes(self, config: 'RunnableConfig', writes: 'Sequence[tuple[str, Any]]', task_id: 'str', task_path: 'str' = '') -> 'None'`
  Save a list of writes to the in-memory storage.
  
  This method saves a list of writes to the in-memory storage. The writes are associated
  with the provided config.
  
  Args:
      config: The config to associate with the writes.
      writes: The writes to save.
      task_id: Identifier for the task creating the writes.
      task_path: Path of the task creating the writes.
  
  Returns:
      RunnableConfig: The updated config containing the saved writes' timestamp.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'writes': 'collections.abc.Sequence[tuple[str, typing.Any]]', 'task_id': "<class 'str'>", 'task_path': "<class 'str'>", 'return': "<class 'NoneType'>"}

######## 类: `PersistentDict`(defaultdict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/memory/__init__.py`

**描述**:
  Persistent dictionary with an API compatible with shelve and anydbm.
  
  The dict is kept in memory, so the dictionary operations run as fast as
  a regular dictionary.
  
  Write to disk is delayed until close or sync (similar to gdbm's fast mode).
  
  Input file format is automatically discovered.
  Output file format is selectable between pickle, json, and csv.
  All three serialization formats are backed by fast C implementations.
  
  Adapted from https://code.activestate.com/recipes/576642-persistent-dict-with-multiple-standard-file-format/

**属性**:
- `clear`: method_descriptor
- `copy`: method_descriptor
- `default_factory`: member_descriptor
- `fromkeys`: builtin_function_or_method
- `get`: method_descriptor
- `items`: method_descriptor
- `keys`: method_descriptor
- `pop`: method_descriptor
- `popitem`: method_descriptor
- `setdefault`: method_descriptor
- `update`: method_descriptor
- `values`: method_descriptor

**方法**:
##### `close(self) -> 'None'`
*类型提示*: {'return': "<class 'NoneType'>"}
##### `dump(self, fileobj: 'Any') -> 'None'`
*类型提示*: {'fileobj': 'typing.Any', 'return': "<class 'NoneType'>"}
##### `load(self) -> 'None'`
*类型提示*: {'return': "<class 'NoneType'>"}
##### `sync(self) -> 'None'`
Write dict to disk
*类型提示*: {'return': "<class 'NoneType'>"}

###### 模块: `langgraph.checkpoint.serde`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/checkpoint/serde/__init__.py`

#### 模块: `langgraph.config`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/config.py`


## 函数
###### 函数: `get_config`
**签名**: `get_config() -> langchain_core.runnables.config.RunnableConfig`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/config.py`

**类型提示**:
- `return`: <class 'langchain_core.runnables.config.RunnableConfig'>

###### 函数: `get_store`
**签名**: `get_store() -> langgraph.store.base.BaseStore`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/config.py`

**描述**:
  Access LangGraph store from inside a graph node or entrypoint task at runtime.
  
  Can be called from inside any [`StateGraph`][langgraph.graph.StateGraph] node or
  functional API [`task`][langgraph.func.task], as long as the `StateGraph` or the [`entrypoint`][langgraph.func.entrypoint]
  was initialized with a store, e.g.:
  
  ```python
  # with StateGraph
  graph = (
      StateGraph(...)
      ...
      .compile(store=store)
  )
  
  # or with entrypoint
  @entrypoint(store=store)
  def workflow(inputs):
      ...
  ```
  
  !!! warning "Async with Python < 3.11"
  
      If you are using Python < 3.11 and are running LangGraph asynchronously,
      `get_store()` won't work since it uses [`contextvar`](https://docs.python.org/3/library/contextvars.html) propagation (only available in [Python >= 3.11](https://docs.python.org/3/library/asyncio-task.html#asyncio.create_task)).
  
  
  Example: Using with `StateGraph`
      ```python
      from typing_extensions import TypedDict
      from langgraph.graph import StateGraph, START
      from langgraph.store.memory import InMemoryStore
      from langgraph.config import get_store
  
      store = InMemoryStore()
      store.put(("values",), "foo", {"bar": 2})
  
  
      class State(TypedDict):
          foo: int
  
  
      def my_node(state: State):
          my_store = get_store()
          stored_value = my_store.get(("values",), "foo").value["bar"]
          return {"foo": stored_value + 1}
  
  
      graph = (
          StateGraph(State)
          .add_node(my_node)
          .add_edge(START, "my_node")
          .compile(store=store)
      )
  
      graph.invoke({"foo": 1})
      ```
  
      ```pycon
      {"foo": 3}
      ```
  
  Example: Using with functional API
      ```python
      from langgraph.func import entrypoint, task
      from langgraph.store.memory import InMemoryStore
      from langgraph.config import get_store
  
      store = InMemoryStore()
      store.put(("values",), "foo", {"bar": 2})
  
  
      @task
      def my_task(value: int):
          my_store = get_store()
          stored_value = my_store.get(("values",), "foo").value["bar"]
          return stored_value + 1
  
  
      @entrypoint(store=store)
      def workflow(value: int):
          return my_task(value).result()
  
  
      workflow.invoke(1)
      ```
  
      ```pycon
      3
      ```

**类型提示**:
- `return`: <class 'langgraph.store.base.BaseStore'>

###### 函数: `get_stream_writer`
**签名**: `get_stream_writer() -> collections.abc.Callable[[typing.Any], None]`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/config.py`

**描述**:
  Access LangGraph [`StreamWriter`][langgraph.types.StreamWriter] from inside a graph node or entrypoint task at runtime.
  
  Can be called from inside any [`StateGraph`][langgraph.graph.StateGraph] node or
  functional API [`task`][langgraph.func.task].
  
  !!! warning "Async with Python < 3.11"
  
      If you are using Python < 3.11 and are running LangGraph asynchronously,
      `get_stream_writer()` won't work since it uses [`contextvar`](https://docs.python.org/3/library/contextvars.html) propagation (only available in [Python >= 3.11](https://docs.python.org/3/library/asyncio-task.html#asyncio.create_task)).
  
  Example: Using with `StateGraph`
      ```python
      from typing_extensions import TypedDict
      from langgraph.graph import StateGraph, START
      from langgraph.config import get_stream_writer
  
  
      class State(TypedDict):
          foo: int
  
  
      def my_node(state: State):
          my_stream_writer = get_stream_writer()
          my_stream_writer({"custom_data": "Hello!"})
          return {"foo": state["foo"] + 1}
  
  
      graph = (
          StateGraph(State)
          .add_node(my_node)
          .add_edge(START, "my_node")
          .compile(store=store)
      )
  
      for chunk in graph.stream({"foo": 1}, stream_mode="custom"):
          print(chunk)
      ```
  
      ```pycon
      {"custom_data": "Hello!"}
      ```
  
  Example: Using with functional API
      ```python
      from langgraph.func import entrypoint, task
      from langgraph.config import get_stream_writer
  
  
      @task
      def my_task(value: int):
          my_stream_writer = get_stream_writer()
          my_stream_writer({"custom_data": "Hello!"})
          return value + 1
  
  
      @entrypoint(store=store)
      def workflow(value: int):
          return my_task(value).result()
  
  
      for chunk in workflow.stream(1, stream_mode="custom"):
          print(chunk)
      ```
  
      ```pycon
      {"custom_data": "Hello!"}
      ```

**类型提示**:
- `return`: collections.abc.Callable[[typing.Any], None]

#### 模块: `langgraph.constants`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/constants.py`

#### 模块: `langgraph.errors`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/errors.py`


## 类
###### 类: `EmptyInputError`(Exception)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/errors.py`

**描述**:
Raised when graph receives an empty input.

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

###### 类: `ErrorCode`(Enum)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/errors.py`

**描述**:
  Create a collection of name/value pairs.
  
  Example enumeration:
  
  >>> class Color(Enum):
  ...     RED = 1
  ...     BLUE = 2
  ...     GREEN = 3
  
  Access them by:
  
  - attribute access:
  
    >>> Color.RED
    <Color.RED: 1>
  
  - value lookup:
  
    >>> Color(1)
    <Color.RED: 1>
  
  - name lookup:
  
    >>> Color['RED']
    <Color.RED: 1>
  
  Enumerations can be iterated over, and know how many members they have:
  
  >>> len(Color)
  3
  
  >>> list(Color)
  [<Color.RED: 1>, <Color.BLUE: 2>, <Color.GREEN: 3>]
  
  Methods can be added to enumerations, and members can have their own
  attributes -- see the documentation for details.

**属性**:
- `GRAPH_RECURSION_LIMIT`: ErrorCode
- `INVALID_CHAT_HISTORY`: ErrorCode
- `INVALID_CONCURRENT_GRAPH_UPDATE`: ErrorCode
- `INVALID_GRAPH_NODE_RETURN_VALUE`: ErrorCode
- `MULTIPLE_SUBGRAPHS`: ErrorCode
- `name`: property
- `value`: property

###### 类: `GraphBubbleUp`(Exception)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/errors.py`

**描述**:
Common base class for all non-exit exceptions.

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

###### 类: `GraphInterrupt`(GraphBubbleUp)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/errors.py`

**描述**:
  Raised when a subgraph is interrupted, suppressed by the root graph.
  Never raised directly, or surfaced to the user.

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

###### 类: `GraphRecursionError`(RecursionError)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/errors.py`

**描述**:
  Raised when the graph has exhausted the maximum number of steps.
  
  This prevents infinite loops. To increase the maximum number of steps,
  run your graph with a config specifying a higher `recursion_limit`.
  
  Troubleshooting guides:
  
  - [`GRAPH_RECURSION_LIMIT`](https://docs.langchain.com/oss/python/langgraph/GRAPH_RECURSION_LIMIT)
  
  Examples:
  
      graph = builder.compile()
      graph.invoke(
          {"messages": [("user", "Hello, world!")]},
          # The config is the second positional argument
          {"recursion_limit": 1000},
      )

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

###### 类: `InvalidUpdateError`(Exception)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/errors.py`

**描述**:
  Raised when attempting to update a channel with an invalid set of updates.
  
  Troubleshooting guides:
  
  - [`INVALID_CONCURRENT_GRAPH_UPDATE`](https://docs.langchain.com/oss/python/langgraph/INVALID_CONCURRENT_GRAPH_UPDATE)
  - [`INVALID_GRAPH_NODE_RETURN_VALUE`](https://docs.langchain.com/oss/python/langgraph/INVALID_GRAPH_NODE_RETURN_VALUE)

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

###### 类: `NodeInterrupt`(GraphInterrupt)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/errors.py`

**描述**:
Raised by a node to interrupt execution.

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

###### 类: `ParentCommand`(GraphBubbleUp)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/errors.py`

**描述**:
Common base class for all non-exit exceptions.

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

###### 类: `TaskNotFound`(Exception)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/errors.py`

**描述**:
Raised when the executor is unable to find a task (for distributed mode).

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor


## 函数
###### 函数: `create_error_message`
**签名**: `create_error_message(*, message: 'str', error_code: 'ErrorCode') -> 'str'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/errors.py`

**类型提示**:
- `message`: <class 'str'>
- `error_code`: <enum 'ErrorCode'>
- `return`: <class 'str'>

#### 模块: `langgraph.graph`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/graph/__init__.py`


## 子模块
###### 模块: `langgraph.graph.message`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/graph/message.py`


## 类
######## 类: `MessageGraph`(StateGraph)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/graph/message.py`

**描述**:
  A StateGraph where every node receives a list of messages as input and returns one or more messages as output.
  
  MessageGraph is a subclass of StateGraph whose entire state is a single, append-only* list of messages.
  Each node in a MessageGraph takes a list of messages as input and returns zero or more
  messages as output. The `add_messages` function is used to merge the output messages from each node
  into the existing list of messages in the graph's state.
  
  Examples:
      ```pycon
      >>> from langgraph.graph.message import MessageGraph
      ...
      >>> builder = MessageGraph()
      >>> builder.add_node("chatbot", lambda state: [("assistant", "Hello!")])
      >>> builder.set_entry_point("chatbot")
      >>> builder.set_finish_point("chatbot")
      >>> builder.compile().invoke([("user", "Hi there.")])
      [HumanMessage(content="Hi there.", id='...'), AIMessage(content="Hello!", id='...')]
      ```
  
      ```pycon
      >>> from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
      >>> from langgraph.graph.message import MessageGraph
      ...
      >>> builder = MessageGraph()
      >>> builder.add_node(
      ...     "chatbot",
      ...     lambda state: [
      ...         AIMessage(
      ...             content="Hello!",
      ...             tool_calls=[{"name": "search", "id": "123", "args": {"query": "X"}}],
      ...         )
      ...     ],
      ... )
      >>> builder.add_node(
      ...     "search", lambda state: [ToolMessage(content="Searching...", tool_call_id="123")]
      ... )
      >>> builder.set_entry_point("chatbot")
      >>> builder.add_edge("chatbot", "search")
      >>> builder.set_finish_point("search")
      >>> builder.compile().invoke([HumanMessage(content="Hi there. Can you search for X?")])
      {'messages': [HumanMessage(content="Hi there. Can you search for X?", id='b8b7d8f4-7f4d-4f4d-9c1d-f8b8d8f4d9c1'),
                   AIMessage(content="Hello!", id='f4d9c1d8-8d8f-4d9c-b8b7-d8f4f4d9c1d8'),
                   ToolMessage(content="Searching...", id='d8f4f4d9-c1d8-4f4d-b8b7-d8f4f4d9c1d8', tool_call_id="123")]}
      ```

**方法**:
##### `add_conditional_edges(self, source: 'str', path: 'Callable[..., Hashable | Sequence[Hashable]] | Callable[..., Awaitable[Hashable | Sequence[Hashable]]] | Runnable[Any, Hashable | Sequence[Hashable]]', path_map: 'dict[Hashable, str] | list[str] | None' = None) -> 'Self'`
  Add a conditional edge from the starting node to any number of destination nodes.
  
  Args:
      source: The starting node. This conditional edge will run when
          exiting this node.
      path: The callable that determines the next node or nodes.
  
          If not specifying `path_map` it should return one or more nodes.
  
          If it returns `'END'`, the graph will stop execution.
      path_map: Optional mapping of paths to node names.
  
          If omitted the paths returned by `path` should be node names.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
  
  !!! warning
      Without type hints on the `path` function's return value (e.g., `-> Literal["foo", "__end__"]:`)
      or a path_map, the graph visualization assumes the edge could transition to any node in the graph.
*类型提示*: {'source': "<class 'str'>", 'path': 'typing.Union[collections.abc.Callable[..., collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]], collections.abc.Callable[..., collections.abc.Awaitable[collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]], langchain_core.runnables.base.Runnable[typing.Any, collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]]', 'path_map': 'dict[collections.abc.Hashable, str] | list[str] | None', 'return': 'typing.Self'}
##### `add_edge(self, start_key: 'str | list[str]', end_key: 'str') -> 'Self'`
  Add a directed edge from the start node (or list of start nodes) to the end node.
  
  When a single start node is provided, the graph will wait for that node to complete
  before executing the end node. When multiple start nodes are provided,
  the graph will wait for ALL of the start nodes to complete before executing the end node.
  
  Args:
      start_key: The key(s) of the start node(s) of the edge.
      end_key: The key of the end node of the edge.
  
  Raises:
      ValueError: If the start key is `'END'` or if the start key or end key is not present in the graph.
  
  Returns:
      Self: The instance of the `StateGraph`, allowing for method chaining.
*类型提示*: {'start_key': 'str | list[str]', 'end_key': "<class 'str'>", 'return': 'typing.Self'}
##### `add_node(self, node: 'str | StateNode[NodeInputT, ContextT]', action: 'StateNode[NodeInputT, ContextT] | None' = None, *, defer: 'bool' = False, metadata: 'dict[str, Any] | None' = None, input_schema: 'type[NodeInputT] | None' = None, retry_policy: 'RetryPolicy | Sequence[RetryPolicy] | None' = None, cache_policy: 'CachePolicy | None' = None, destinations: 'dict[str, str] | tuple[str, ...] | None' = None, **kwargs: 'Unpack[DeprecatedKwargs]') -> 'Self'`
  Add a new node to the `StateGraph`.
  
  Args:
      node: The function or runnable this node will run.
  
          If a string is provided, it will be used as the node name, and action will be used as the function or runnable.
      action: The action associated with the node.
          Will be used as the node function or runnable if `node` is a string (node name).
      defer: Whether to defer the execution of the node until the run is about to end.
      metadata: The metadata associated with the node.
      input_schema: The input schema for the node. (Default: the graph's state schema)
      retry_policy: The retry policy for the node.
  
          If a sequence is provided, the first matching policy will be applied.
      cache_policy: The cache policy for the node.
      destinations: Destinations that indicate where a node can route to.
  
          Useful for edgeless graphs with nodes that return `Command` objects.
  
          If a `dict` is provided, the keys will be used as the target node names and the values will be used as the labels for the edges.
  
          If a `tuple` is provided, the values will be used as the target node names.
  
          !!! note
  
              This is only used for graph rendering and doesn't have any effect on the graph execution.
  
  Example:
      ```python
      from typing_extensions import TypedDict
  
      from langchain_core.runnables import RunnableConfig
      from langgraph.graph import START, StateGraph
  
  
      class State(TypedDict):
          x: int
  
  
      def my_node(state: State, config: RunnableConfig) -> State:
          return {"x": state["x"] + 1}
  
  
      builder = StateGraph(State)
      builder.add_node(my_node)  # node name will be 'my_node'
      builder.add_edge(START, "my_node")
      graph = builder.compile()
      graph.invoke({"x": 1})
      # {'x': 2}
      ```
  
  Example: Customize the name:
      ```python
      builder = StateGraph(State)
      builder.add_node("my_fair_node", my_node)
      builder.add_edge(START, "my_fair_node")
      graph = builder.compile()
      graph.invoke({"x": 1})
      # {'x': 2}
      ```
  
  Returns:
      Self: The instance of the `StateGraph`, allowing for method chaining.
*类型提示*: {'node': 'typing.Union[str, langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any]]', 'action': 'typing.Union[langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any], NoneType]', 'defer': "<class 'bool'>", 'metadata': 'dict[str, typing.Any] | None', 'input_schema': 'type[~NodeInputT] | None', 'retry_policy': 'langgraph.types.RetryPolicy | collections.abc.Sequence[langgraph.types.RetryPolicy] | None', 'cache_policy': 'langgraph.types.CachePolicy | None', 'destinations': 'dict[str, str] | tuple[str, ...] | None', 'kwargs': 'typing.Unpack[langgraph._internal._typing.DeprecatedKwargs]', 'return': 'typing.Self'}
##### `add_sequence(self, nodes: 'Sequence[StateNode[NodeInputT, ContextT] | tuple[str, StateNode[NodeInputT, ContextT]]]') -> 'Self'`
  Add a sequence of nodes that will be executed in the provided order.
  
  Args:
      nodes: A sequence of `StateNode` (callables that accept a `state` arg) or `(name, StateNode)` tuples.
  
          If no names are provided, the name will be inferred from the node object (e.g. a `Runnable` or a `Callable` name).
  
          Each node will be executed in the order provided.
  
  Raises:
      ValueError: If the sequence is empty.
      ValueError: If the sequence contains duplicate node names.
  
  Returns:
      Self: The instance of the `StateGraph`, allowing for method chaining.
*类型提示*: {'nodes': 'collections.abc.Sequence[typing.Union[langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any], tuple[str, typing.Union[langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any]]]]]', 'return': 'typing.Self'}
##### `compile(self, checkpointer: 'Checkpointer' = None, *, cache: 'BaseCache | None' = None, store: 'BaseStore | None' = None, interrupt_before: 'All | list[str] | None' = None, interrupt_after: 'All | list[str] | None' = None, debug: 'bool' = False, name: 'str | None' = None) -> 'CompiledStateGraph[StateT, ContextT, InputT, OutputT]'`
  Compiles the `StateGraph` into a `CompiledStateGraph` object.
  
  The compiled graph implements the `Runnable` interface and can be invoked,
  streamed, batched, and run asynchronously.
  
  Args:
      checkpointer: A checkpoint saver object or flag.
  
          If provided, this `Checkpointer` serves as a fully versioned "short-term memory" for the graph,
          allowing it to be paused, resumed, and replayed from any point.
  
          If `None`, it may inherit the parent graph's checkpointer when used as a subgraph.
  
          If `False`, it will not use or inherit any checkpointer.
      interrupt_before: An optional list of node names to interrupt before.
      interrupt_after: An optional list of node names to interrupt after.
      debug: A flag indicating whether to enable debug mode.
      name: The name to use for the compiled graph.
  
  Returns:
      CompiledStateGraph: The compiled `StateGraph`.
*类型提示*: {'checkpointer': 'None | bool | langgraph.checkpoint.base.BaseCheckpointSaver', 'cache': 'langgraph.cache.base.BaseCache | None', 'store': 'langgraph.store.base.BaseStore | None', 'interrupt_before': "typing.Union[typing.Literal['*'], list[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], list[str], NoneType]", 'debug': "<class 'bool'>", 'name': 'str | None', 'return': 'langgraph.graph.state.CompiledStateGraph[~StateT, ~ContextT, ~InputT, ~OutputT]'}
##### `set_conditional_entry_point(self, path: 'Callable[..., Hashable | Sequence[Hashable]] | Callable[..., Awaitable[Hashable | Sequence[Hashable]]] | Runnable[Any, Hashable | Sequence[Hashable]]', path_map: 'dict[Hashable, str] | list[str] | None' = None) -> 'Self'`
  Sets a conditional entry point in the graph.
  
  Args:
      path: The callable that determines the next node or nodes.
  
          If not specifying `path_map` it should return one or more nodes.
  
          If it returns END, the graph will stop execution.
      path_map: Optional mapping of paths to node names.
  
          If omitted the paths returned by `path` should be node names.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
*类型提示*: {'path': 'typing.Union[collections.abc.Callable[..., collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]], collections.abc.Callable[..., collections.abc.Awaitable[collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]], langchain_core.runnables.base.Runnable[typing.Any, collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]]', 'path_map': 'dict[collections.abc.Hashable, str] | list[str] | None', 'return': 'typing.Self'}
##### `set_entry_point(self, key: 'str') -> 'Self'`
  Specifies the first node to be called in the graph.
  
  Equivalent to calling `add_edge(START, key)`.
  
  Parameters:
      key (str): The key of the node to set as the entry point.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
*类型提示*: {'key': "<class 'str'>", 'return': 'typing.Self'}
##### `set_finish_point(self, key: 'str') -> 'Self'`
  Marks a node as a finish point of the graph.
  
  If the graph reaches this node, it will cease execution.
  
  Parameters:
      key (str): The key of the node to set as the finish point.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
*类型提示*: {'key': "<class 'str'>", 'return': 'typing.Self'}
##### `validate(self, interrupt: 'Sequence[str] | None' = None) -> 'Self'`
*类型提示*: {'interrupt': 'collections.abc.Sequence[str] | None', 'return': 'typing.Self'}

######## 类: `MessagesState`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/graph/message.py`

**描述**:
  dict() -> new empty dictionary
  dict(mapping) -> new dictionary initialized from a mapping object's
      (key, value) pairs
  dict(iterable) -> new dictionary initialized as if via:
      d = {}
      for k, v in iterable:
          d[k] = v
  dict(**kwargs) -> new dictionary initialized with the name=value pairs
      in the keyword argument list.  For example:  dict(one=1, two=2)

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
######## 函数: `add_messages`
**签名**: `add_messages(left: 'Messages | None' = None, right: 'Messages | None' = None, **kwargs: 'Any') -> 'Messages | Callable[[Messages, Messages], Messages]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/graph/message.py`

**描述**:
  Merges two lists of messages, updating existing messages by ID.
  
  By default, this ensures the state is "append-only", unless the
  new message has the same ID as an existing message.
  
  Args:
      left: The base list of `Messages`.
      right: The list of `Messages` (or single `Message`) to merge
          into the base list.
      format: The format to return messages in. If `None` then `Messages` will be
          returned as is. If `langchain-openai` then `Messages` will be returned as
          `BaseMessage` objects with their contents formatted to match OpenAI message
          format, meaning contents can be string, `'text'` blocks, or `'image_url'` blocks
          and tool responses are returned as their own `ToolMessage` objects.
  
          !!! important "Requirement"
  
              Must have `langchain-core>=0.3.11` installed to use this feature.
  
  Returns:
      A new list of messages with the messages from `right` merged into `left`.
      If a message in `right` has the same ID as a message in `left`, the
          message from `right` will replace the message from `left`.
  
  Example: Basic usage
      ```python
      from langchain_core.messages import AIMessage, HumanMessage
  
      msgs1 = [HumanMessage(content="Hello", id="1")]
      msgs2 = [AIMessage(content="Hi there!", id="2")]
      add_messages(msgs1, msgs2)
      # [HumanMessage(content='Hello', id='1'), AIMessage(content='Hi there!', id='2')]
      ```
  
  Example: Overwrite existing message
      ```python
      msgs1 = [HumanMessage(content="Hello", id="1")]
      msgs2 = [HumanMessage(content="Hello again", id="1")]
      add_messages(msgs1, msgs2)
      # [HumanMessage(content='Hello again', id='1')]
      ```
  
  Example: Use in a StateGraph
      ```python
      from typing import Annotated
      from typing_extensions import TypedDict
      from langgraph.graph import StateGraph
  
  
      class State(TypedDict):
          messages: Annotated[list, add_messages]
  
  
      builder = StateGraph(State)
      builder.add_node("chatbot", lambda state: {"messages": [("assistant", "Hello")]})
      builder.set_entry_point("chatbot")
      builder.set_finish_point("chatbot")
      graph = builder.compile()
      graph.invoke({})
      # {'messages': [AIMessage(content='Hello', id=...)]}
      ```
  
  Example: Use OpenAI message format
      ```python
      from typing import Annotated
      from typing_extensions import TypedDict
      from langgraph.graph import StateGraph, add_messages
  
  
      class State(TypedDict):
          messages: Annotated[list, add_messages(format="langchain-openai")]
  
  
      def chatbot_node(state: State) -> list:
          return {
              "messages": [
                  {
                      "role": "user",
                      "content": [
                          {
                              "type": "text",
                              "text": "Here's an image:",
                              "cache_control": {"type": "ephemeral"},
                          },
                          {
                              "type": "image",
                              "source": {
                                  "type": "base64",
                                  "media_type": "image/jpeg",
                                  "data": "1234",
                              },
                          },
                      ],
                  },
              ]
          }
  
  
      builder = StateGraph(State)
      builder.add_node("chatbot", chatbot_node)
      builder.set_entry_point("chatbot")
      builder.set_finish_point("chatbot")
      graph = builder.compile()
      graph.invoke({"messages": []})
      # {
      #     'messages': [
      #         HumanMessage(
      #             content=[
      #                 {"type": "text", "text": "Here's an image:"},
      #                 {
      #                     "type": "image_url",
      #                     "image_url": {"url": "data:image/jpeg;base64,1234"},
      #                 },
      #             ],
      #         ),
      #     ]
      # }
      ```

**类型提示**:
- `left`: list[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]] | langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any] | None
- `right`: list[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]] | langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any] | None
- `kwargs`: typing.Any
- `return`: list[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]] | langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any] | collections.abc.Callable[[list[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]] | langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any], list[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]] | langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]], list[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]] | langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]]

######## 函数: `push_message`
**签名**: `push_message(message: 'MessageLikeRepresentation | BaseMessageChunk', *, state_key: 'str | None' = 'messages') -> 'AnyMessage'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/graph/message.py`

**描述**:
  Write a message manually to the `messages` / `messages-tuple` stream mode.
  
  Will automatically write to the channel specified in the `state_key` unless `state_key` is `None`.

**类型提示**:
- `message`: langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any] | langchain_core.messages.base.BaseMessageChunk
- `state_key`: str | None
- `return`: typing.Union[langchain_core.messages.ai.AIMessage, langchain_core.messages.human.HumanMessage, langchain_core.messages.chat.ChatMessage, langchain_core.messages.system.SystemMessage, langchain_core.messages.function.FunctionMessage, langchain_core.messages.tool.ToolMessage, langchain_core.messages.ai.AIMessageChunk, langchain_core.messages.human.HumanMessageChunk, langchain_core.messages.chat.ChatMessageChunk, langchain_core.messages.system.SystemMessageChunk, langchain_core.messages.function.FunctionMessageChunk, langchain_core.messages.tool.ToolMessageChunk]

###### 模块: `langgraph.graph.state`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/graph/state.py`


## 类
######## 类: `CompiledStateGraph`(Pregel, Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/graph/state.py`

**描述**:
  Pregel manages the runtime behavior for LangGraph applications.
  
  ## Overview
  
  Pregel combines [**actors**](https://en.wikipedia.org/wiki/Actor_model)
  and **channels** into a single application.
  **Actors** read data from channels and write data to channels.
  Pregel organizes the execution of the application into multiple steps,
  following the **Pregel Algorithm**/**Bulk Synchronous Parallel** model.
  
  Each step consists of three phases:
  
  - **Plan**: Determine which **actors** to execute in this step. For example,
      in the first step, select the **actors** that subscribe to the special
      **input** channels; in subsequent steps,
      select the **actors** that subscribe to channels updated in the previous step.
  - **Execution**: Execute all selected **actors** in parallel,
      until all complete, or one fails, or a timeout is reached. During this
      phase, channel updates are invisible to actors until the next step.
  - **Update**: Update the channels with the values written by the **actors**
      in this step.
  
  Repeat until no **actors** are selected for execution, or a maximum number of
  steps is reached.
  
  ## Actors
  
  An **actor** is a `PregelNode`.
  It subscribes to channels, reads data from them, and writes data to them.
  It can be thought of as an **actor** in the Pregel algorithm.
  `PregelNodes` implement LangChain's
  Runnable interface.
  
  ## Channels
  
  Channels are used to communicate between actors (`PregelNodes`).
  Each channel has a value type, an update type, and an update function – which
  takes a sequence of updates and
  modifies the stored value. Channels can be used to send data from one chain to
  another, or to send data from a chain to itself in a future step. LangGraph
  provides a number of built-in channels:
  
  ### Basic channels: LastValue and Topic
  
  - `LastValue`: The default channel, stores the last value sent to the channel,
     useful for input and output values, or for sending data from one step to the next
  - `Topic`: A configurable PubSub Topic, useful for sending multiple values
     between *actors*, or for accumulating output. Can be configured to deduplicate
     values, and/or to accumulate values over the course of multiple steps.
  
  ### Advanced channels: Context and BinaryOperatorAggregate
  
  - `Context`: exposes the value of a context manager, managing its lifecycle.
      Useful for accessing external resources that require setup and/or teardown. e.g.
      `client = Context(httpx.Client)`
  - `BinaryOperatorAggregate`: stores a persistent value, updated by applying
      a binary operator to the current value and each update
      sent to the channel, useful for computing aggregates over multiple steps. e.g.
      `total = BinaryOperatorAggregate(int, operator.add)`
  
  ## Examples
  
  Most users will interact with Pregel via a
  [StateGraph (Graph API)][langgraph.graph.StateGraph] or via an
  [entrypoint (Functional API)][langgraph.func.entrypoint].
  
  However, for **advanced** use cases, Pregel can be used directly. If you're
  not sure whether you need to use Pregel directly, then the answer is probably no
  - you should use the Graph API or Functional API instead. These are higher-level
  interfaces that will compile down to Pregel under the hood.
  
  Here are some examples to give you a sense of how it works:
  
  Example: Single node application
      ```python
      from langgraph.channels import EphemeralValue
      from langgraph.pregel import Pregel, NodeBuilder
  
      node1 = (
          NodeBuilder().subscribe_only("a")
          .do(lambda x: x + x)
          .write_to("b")
      )
  
      app = Pregel(
          nodes={"node1": node1},
          channels={
              "a": EphemeralValue(str),
              "b": EphemeralValue(str),
          },
          input_channels=["a"],
          output_channels=["b"],
      )
  
      app.invoke({"a": "foo"})
      ```
  
      ```con
      {'b': 'foofoo'}
      ```
  
  Example: Using multiple nodes and multiple output channels
      ```python
      from langgraph.channels import LastValue, EphemeralValue
      from langgraph.pregel import Pregel, NodeBuilder
  
      node1 = (
          NodeBuilder().subscribe_only("a")
          .do(lambda x: x + x)
          .write_to("b")
      )
  
      node2 = (
          NodeBuilder().subscribe_to("b")
          .do(lambda x: x["b"] + x["b"])
          .write_to("c")
      )
  
  
      app = Pregel(
          nodes={"node1": node1, "node2": node2},
          channels={
              "a": EphemeralValue(str),
              "b": LastValue(str),
              "c": EphemeralValue(str),
          },
          input_channels=["a"],
          output_channels=["b", "c"],
      )
  
      app.invoke({"a": "foo"})
      ```
  
      ```con
      {'b': 'foofoo', 'c': 'foofoofoofoo'}
      ```
  
  Example: Using a Topic channel
      ```python
      from langgraph.channels import LastValue, EphemeralValue, Topic
      from langgraph.pregel import Pregel, NodeBuilder
  
      node1 = (
          NodeBuilder().subscribe_only("a")
          .do(lambda x: x + x)
          .write_to("b", "c")
      )
  
      node2 = (
          NodeBuilder().subscribe_only("b")
          .do(lambda x: x + x)
          .write_to("c")
      )
  
  
      app = Pregel(
          nodes={"node1": node1, "node2": node2},
          channels={
              "a": EphemeralValue(str),
              "b": EphemeralValue(str),
              "c": Topic(str, accumulate=True),
          },
          input_channels=["a"],
          output_channels=["c"],
      )
  
      app.invoke({"a": "foo"})
      ```
  
      ```pycon
      {"c": ["foofoo", "foofoofoofoo"]}
      ```
  
  Example: Using a `BinaryOperatorAggregate` channel
      ```python
      from langgraph.channels import EphemeralValue, BinaryOperatorAggregate
      from langgraph.pregel import Pregel, NodeBuilder
  
  
      node1 = (
          NodeBuilder().subscribe_only("a")
          .do(lambda x: x + x)
          .write_to("b", "c")
      )
  
      node2 = (
          NodeBuilder().subscribe_only("b")
          .do(lambda x: x + x)
          .write_to("c")
      )
  
  
      def reducer(current, update):
          if current:
              return current + " | " + update
          else:
              return update
  
  
      app = Pregel(
          nodes={"node1": node1, "node2": node2},
          channels={
              "a": EphemeralValue(str),
              "b": EphemeralValue(str),
              "c": BinaryOperatorAggregate(str, operator=reducer),
          },
          input_channels=["a"],
          output_channels=["c"],
      )
  
      app.invoke({"a": "foo"})
      ```
  
      ```con
      {'c': 'foofoo | foofoofoofoo'}
      ```
  
  Example: Introducing a cycle
      This example demonstrates how to introduce a cycle in the graph, by having
      a chain write to a channel it subscribes to.
  
      Execution will continue until a `None` value is written to the channel.
  
      ```python
      from langgraph.channels import EphemeralValue
      from langgraph.pregel import Pregel, NodeBuilder, ChannelWriteEntry
  
      example_node = (
          NodeBuilder()
          .subscribe_only("value")
          .do(lambda x: x + x if len(x) < 10 else None)
          .write_to(ChannelWriteEntry(channel="value", skip_none=True))
      )
  
      app = Pregel(
          nodes={"example_node": example_node},
          channels={
              "value": EphemeralValue(str),
          },
          input_channels=["value"],
          output_channels=["value"],
      )
  
      app.invoke({"value": "a"})
      ```
  
      ```con
      {'value': 'aaaaaaaaaaaaaaaa'}
      ```

**属性**:
- `cache`: NoneType
- `cache_policy`: NoneType
- `checkpointer`: NoneType
- `config`: NoneType
- `context_schema`: NoneType
- `name`: str
- `retry_policy`: tuple
- `step_timeout`: NoneType
- `store`: NoneType
- `stream_channels`: NoneType
- `stream_eager`: bool
- `stream_mode`: str

**特性 (Properties)**:
- `InputType`
- `OutputType`
- `config_specs` - List configurable fields for this `Runnable`.
- `input_schema` - The type of input this `Runnable` accepts specified as a Pydantic model.
- `output_schema` -   Output schema.
  
          The type of output this `Runnable` produces specified as a Pydantic model.
- `stream_channels_asis`
- `stream_channels_list`

**方法**:
##### `abatch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs `ainvoke` in parallel using `asyncio.gather`.
  
  The default implementation of `batch` works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `abatch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'AsyncIterator[tuple[int, Output | Exception]]'`
  Run `ainvoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A tuple of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `abulk_update_state(self, config: 'RunnableConfig', supersteps: 'Sequence[Sequence[StateUpdate]]') -> 'RunnableConfig'`
  Asynchronously apply updates to the graph state in bulk. Requires a checkpointer to be set.
  
  Args:
      config: The config to apply the updates to.
      supersteps: A list of supersteps, each including a list of updates to apply sequentially to a graph state.
  
          Each update is a tuple of the form `(values, as_node, task_id)` where `task_id` is optional.
  
  Raises:
      ValueError: If no checkpointer is set or no updates are provided.
      InvalidUpdateError: If an invalid update is provided.
  
  Returns:
      RunnableConfig: The updated config.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'supersteps': 'collections.abc.Sequence[collections.abc.Sequence[langgraph.types.StateUpdate]]', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `aclear_cache(self, nodes: 'Sequence[str] | None' = None) -> 'None'`
Asynchronously clear the cache for the given nodes.
*类型提示*: {'nodes': 'collections.abc.Sequence[str] | None', 'return': "<class 'NoneType'>"}
##### `aget_graph(self, config: 'RunnableConfig | None' = None, *, xray: 'int | bool' = False) -> 'Graph'`
Return a drawable representation of the computation graph.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'xray': 'int | bool', 'return': "<class 'langchain_core.runnables.graph.Graph'>"}
##### `aget_state(self, config: 'RunnableConfig', *, subgraphs: 'bool' = False) -> 'StateSnapshot'`
Get the current state of the graph.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'subgraphs': "<class 'bool'>", 'return': "<class 'langgraph.types.StateSnapshot'>"}
##### `aget_state_history(self, config: 'RunnableConfig', *, filter: 'dict[str, Any] | None' = None, before: 'RunnableConfig | None' = None, limit: 'int | None' = None) -> 'AsyncIterator[StateSnapshot]'`
Asynchronously get the history of the state of the graph.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'filter': 'dict[str, typing.Any] | None', 'before': 'langchain_core.runnables.config.RunnableConfig | None', 'limit': 'int | None', 'return': 'collections.abc.AsyncIterator[langgraph.types.StateSnapshot]'}
##### `aget_subgraphs(self, *, namespace: 'str | None' = None, recurse: 'bool' = False) -> 'AsyncIterator[tuple[str, PregelProtocol]]'`
  Get the subgraphs of the graph.
  
  Args:
      namespace: The namespace to filter the subgraphs by.
      recurse: Whether to recurse into the subgraphs.
          If `False`, only the immediate subgraphs will be returned.
  
  Returns:
      An iterator of the `(namespace, subgraph)` pairs.
*类型提示*: {'namespace': 'str | None', 'recurse': "<class 'bool'>", 'return': 'collections.abc.AsyncIterator[tuple[str, langgraph.pregel.protocol.PregelProtocol]]'}
##### `ainvoke(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, stream_mode: 'StreamMode' = 'values', print_mode: 'StreamMode | Sequence[StreamMode]' = (), output_keys: 'str | Sequence[str] | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None, durability: 'Durability | None' = None, **kwargs: 'Any') -> 'dict[str, Any] | Any'`
  Asynchronously run the graph with a single input and config.
  
  Args:
      input: The input data for the graph. It can be a dictionary or any other type.
      config: The configuration for the graph run.
      context: The static context to use for the run.
          !!! version-added "Added in version 0.6.0"
      stream_mode: The stream mode for the graph run.
      print_mode: Accepts the same values as `stream_mode`, but only prints the output to the console, for debugging purposes.
  
          Does not affect the output of the graph in any way.
      output_keys: The output keys to retrieve from the graph run.
      interrupt_before: The nodes to interrupt the graph run before.
      interrupt_after: The nodes to interrupt the graph run after.
      durability: The durability mode for the graph execution, defaults to `"async"`.
  
          Options are:
  
          - `"sync"`: Changes are persisted synchronously before the next step starts.
          - `"async"`: Changes are persisted asynchronously while the next step executes.
          - `"exit"`: Changes are persisted only when the graph exits.
      **kwargs: Additional keyword arguments to pass to the graph run.
  
  Returns:
      The output of the graph run. If `stream_mode` is `"values"`, it returns the latest output.
      If `stream_mode` is not `"values"`, it returns a list of output chunks.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'stream_mode': "typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']", 'print_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']]]", 'output_keys': 'str | collections.abc.Sequence[str] | None', 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'durability': "typing.Optional[typing.Literal['sync', 'async', 'exit']]", 'kwargs': 'typing.Any', 'return': 'dict[str, typing.Any] | typing.Any'}
##### `as_tool(self, args_schema: 'type[BaseModel] | None' = None, *, name: 'str | None' = None, description: 'str | None' = None, arg_types: 'dict[str, type] | None' = None) -> 'BaseTool'`
  .. beta::
     This API is in beta and may change in the future.
  
  Create a `BaseTool` from a `Runnable`.
  
  `as_tool` will instantiate a `BaseTool` with a name, description, and
  `args_schema` from a `Runnable`. Where possible, schemas are inferred
  from `runnable.get_input_schema`.
  
  Alternatively (e.g., if the `Runnable` takes a dict as input and the specific
  `dict` keys are not typed), the schema can be specified directly with
  `args_schema`.
  
  You can also pass `arg_types` to just specify the required arguments and their
  types.
  
  Args:
      args_schema: The schema for the tool.
      name: The name of the tool.
      description: The description of the tool.
      arg_types: A dictionary of argument names to types.
  
  Returns:
      A `BaseTool` instance.
  
  !!! example "`TypedDict` input"
  
      ```python
      from typing_extensions import TypedDict
      from langchain_core.runnables import RunnableLambda
  
  
      class Args(TypedDict):
          a: int
          b: list[int]
  
  
      def f(x: Args) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool()
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `args_schema`"
  
      ```python
      from typing import Any
      from pydantic import BaseModel, Field
      from langchain_core.runnables import RunnableLambda
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
      class FSchema(BaseModel):
          """Apply a function to an integer and list of integers."""
  
          a: int = Field(..., description="Integer")
          b: list[int] = Field(..., description="List of ints")
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(FSchema)
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `arg_types`"
  
      ```python
      from typing import Any
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(arg_types={"a": int, "b": list[int]})
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`str` input"
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: str) -> str:
          return x + "a"
  
  
      def g(x: str) -> str:
          return x + "z"
  
  
      runnable = RunnableLambda(f) | g
      as_tool = runnable.as_tool()
      as_tool.invoke("b")
      ```
##### `assign(self, **kwargs: 'Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any] | Mapping[str, Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any]]') -> 'RunnableSerializable[Any, Any]'`
  Assigns new fields to the `dict` output of this `Runnable`.
  
  ```python
  from langchain_core.language_models.fake import FakeStreamingListLLM
  from langchain_core.output_parsers import StrOutputParser
  from langchain_core.prompts import SystemMessagePromptTemplate
  from langchain_core.runnables import Runnable
  from operator import itemgetter
  
  prompt = (
      SystemMessagePromptTemplate.from_template("You are a nice assistant.")
      + "{question}"
  )
  model = FakeStreamingListLLM(responses=["foo-lish"])
  
  chain: Runnable = prompt | model | {"str": StrOutputParser()}
  
  chain_with_assign = chain.assign(hello=itemgetter("str") | model)
  
  print(chain_with_assign.input_schema.model_json_schema())
  # {'title': 'PromptInput', 'type': 'object', 'properties':
  {'question': {'title': 'Question', 'type': 'string'}}}
  print(chain_with_assign.output_schema.model_json_schema())
  # {'title': 'RunnableSequenceOutput', 'type': 'object', 'properties':
  {'str': {'title': 'Str',
  'type': 'string'}, 'hello': {'title': 'Hello', 'type': 'string'}}}
  ```
  
  Args:
      **kwargs: A mapping of keys to `Runnable` or `Runnable`-like objects
          that will be invoked with the entire output dict of this `Runnable`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'kwargs': 'typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any], collections.abc.Mapping[str, typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any]]]]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `astream(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, stream_mode: 'StreamMode | Sequence[StreamMode] | None' = None, print_mode: 'StreamMode | Sequence[StreamMode]' = (), output_keys: 'str | Sequence[str] | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None, durability: 'Durability | None' = None, subgraphs: 'bool' = False, debug: 'bool | None' = None, **kwargs: 'Unpack[DeprecatedKwargs]') -> 'AsyncIterator[dict[str, Any] | Any]'`
  Asynchronously stream graph steps for a single input.
  
  Args:
      input: The input to the graph.
      config: The configuration to use for the run.
      context: The static context to use for the run.
          !!! version-added "Added in version 0.6.0"
      stream_mode: The mode to stream output, defaults to `self.stream_mode`.
  
          Options are:
  
          - `"values"`: Emit all values in the state after each step, including interrupts.
              When used with functional API, values are emitted once at the end of the workflow.
          - `"updates"`: Emit only the node or task names and updates returned by the nodes or tasks after each step.
              If multiple updates are made in the same step (e.g. multiple nodes are run) then those updates are emitted separately.
          - `"custom"`: Emit custom data from inside nodes or tasks using `StreamWriter`.
          - `"messages"`: Emit LLM messages token-by-token together with metadata for any LLM invocations inside nodes or tasks.
              - Will be emitted as 2-tuples `(LLM token, metadata)`.
          - `"checkpoints"`: Emit an event when a checkpoint is created, in the same format as returned by `get_state()`.
          - `"tasks"`: Emit events when tasks start and finish, including their results and errors.
          - `"debug"`: Emit debug events with as much information as possible for each step.
  
          You can pass a list as the `stream_mode` parameter to stream multiple modes at once.
          The streamed outputs will be tuples of `(mode, data)`.
  
          See [LangGraph streaming guide](https://docs.langchain.com/oss/python/langgraph/streaming) for more details.
      print_mode: Accepts the same values as `stream_mode`, but only prints the output to the console, for debugging purposes.
  
          Does not affect the output of the graph in any way.
      output_keys: The keys to stream, defaults to all non-context channels.
      interrupt_before: Nodes to interrupt before, defaults to all nodes in the graph.
      interrupt_after: Nodes to interrupt after, defaults to all nodes in the graph.
      durability: The durability mode for the graph execution, defaults to `"async"`.
  
          Options are:
  
          - `"sync"`: Changes are persisted synchronously before the next step starts.
          - `"async"`: Changes are persisted asynchronously while the next step executes.
          - `"exit"`: Changes are persisted only when the graph exits.
      subgraphs: Whether to stream events from inside subgraphs, defaults to `False`.
  
          If `True`, the events will be emitted as tuples `(namespace, data)`,
          or `(namespace, mode, data)` if `stream_mode` is a list,
          where `namespace` is a tuple with the path to the node where a subgraph is invoked,
          e.g. `("parent_node:<task_id>", "child_node:<task_id>")`.
  
          See [LangGraph streaming guide](https://docs.langchain.com/oss/python/langgraph/streaming) for more details.
  
  Yields:
      The output of each step in the graph. The output shape depends on the `stream_mode`.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'stream_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']], NoneType]", 'print_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']]]", 'output_keys': 'str | collections.abc.Sequence[str] | None', 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'durability': "typing.Optional[typing.Literal['sync', 'async', 'exit']]", 'subgraphs': "<class 'bool'>", 'debug': 'bool | None', 'kwargs': 'typing.Unpack[langgraph._internal._typing.DeprecatedKwargs]', 'return': 'collections.abc.AsyncIterator[dict[str, typing.Any] | typing.Any]'}
##### `astream_events(self, input: 'Any', config: 'RunnableConfig | None' = None, *, version: "Literal['v1', 'v2']" = 'v2', include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[StreamEvent]'`
  Generate a stream of events.
  
  Use to create an iterator over `StreamEvent` that provide real-time information
  about the progress of the `Runnable`, including `StreamEvent` from intermediate
  results.
  
  A `StreamEvent` is a dictionary with the following schema:
  
  - `event`: Event names are of the format:
      `on_[runnable_type]_(start|stream|end)`.
  - `name`: The name of the `Runnable` that generated the event.
  - `run_id`: Randomly generated ID associated with the given execution of the
      `Runnable` that emitted the event. A child `Runnable` that gets invoked as
      part of the execution of a parent `Runnable` is assigned its own unique ID.
  - `parent_ids`: The IDs of the parent runnables that generated the event. The
      root `Runnable` will have an empty list. The order of the parent IDs is from
      the root to the immediate parent. Only available for v2 version of the API.
      The v1 version of the API will return an empty list.
  - `tags`: The tags of the `Runnable` that generated the event.
  - `metadata`: The metadata of the `Runnable` that generated the event.
  - `data`: The data associated with the event. The contents of this field
      depend on the type of event. See the table below for more details.
  
  Below is a table that illustrates some events that might be emitted by various
  chains. Metadata fields have been omitted from the table for brevity.
  Chain definitions have been included after the table.
  
  !!! note
      This reference table is for the v2 version of the schema.
  
  | event                  | name                 | chunk                               | input                                             | output                                              |
  | ---------------------- | -------------------- | ----------------------------------- | ------------------------------------------------- | --------------------------------------------------- |
  | `on_chat_model_start`  | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   |                                                     |
  | `on_chat_model_stream` | `'[model name]'`     | `AIMessageChunk(content="hello")`   |                                                   |                                                     |
  | `on_chat_model_end`    | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   | `AIMessageChunk(content="hello world")`             |
  | `on_llm_start`         | `'[model name]'`     |                                     | `{'input': 'hello'}`                              |                                                     |
  | `on_llm_stream`        | `'[model name]'`     | `'Hello' `                          |                                                   |                                                     |
  | `on_llm_end`           | `'[model name]'`     |                                     | `'Hello human!'`                                  |                                                     |
  | `on_chain_start`       | `'format_docs'`      |                                     |                                                   |                                                     |
  | `on_chain_stream`      | `'format_docs'`      | `'hello world!, goodbye world!'`    |                                                   |                                                     |
  | `on_chain_end`         | `'format_docs'`      |                                     | `[Document(...)]`                                 | `'hello world!, goodbye world!'`                    |
  | `on_tool_start`        | `'some_tool'`        |                                     | `{"x": 1, "y": "2"}`                              |                                                     |
  | `on_tool_end`          | `'some_tool'`        |                                     |                                                   | `{"x": 1, "y": "2"}`                                |
  | `on_retriever_start`   | `'[retriever name]'` |                                     | `{"query": "hello"}`                              |                                                     |
  | `on_retriever_end`     | `'[retriever name]'` |                                     | `{"query": "hello"}`                              | `[Document(...), ..]`                               |
  | `on_prompt_start`      | `'[template_name]'`  |                                     | `{"question": "hello"}`                           |                                                     |
  | `on_prompt_end`        | `'[template_name]'`  |                                     | `{"question": "hello"}`                           | `ChatPromptValue(messages: [SystemMessage, ...])`   |
  
  In addition to the standard events, users can also dispatch custom events (see example below).
  
  Custom events will be only be surfaced with in the v2 version of the API!
  
  A custom event has following format:
  
  | Attribute   | Type   | Description                                                                                               |
  | ----------- | ------ | --------------------------------------------------------------------------------------------------------- |
  | `name`      | `str`  | A user defined name for the event.                                                                        |
  | `data`      | `Any`  | The data associated with the event. This can be anything, though we suggest making it JSON serializable.  |
  
  Here are declarations associated with the standard events shown above:
  
  `format_docs`:
  
  ```python
  def format_docs(docs: list[Document]) -> str:
      '''Format the docs.'''
      return ", ".join([doc.page_content for doc in docs])
  
  
  format_docs = RunnableLambda(format_docs)
  ```
  
  `some_tool`:
  
  ```python
  @tool
  def some_tool(x: int, y: str) -> dict:
      '''Some_tool.'''
      return {"x": x, "y": y}
  ```
  
  `prompt`:
  
  ```python
  template = ChatPromptTemplate.from_messages(
      [
          ("system", "You are Cat Agent 007"),
          ("human", "{question}"),
      ]
  ).with_config({"run_name": "my_template", "tags": ["my_template"]})
  ```
  
  !!! example
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      async def reverse(s: str) -> str:
          return s[::-1]
  
  
      chain = RunnableLambda(func=reverse)
  
      events = [
          event async for event in chain.astream_events("hello", version="v2")
      ]
  
      # Will produce the following events
      # (run_id, and parent_ids has been omitted for brevity):
      [
          {
              "data": {"input": "hello"},
              "event": "on_chain_start",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"chunk": "olleh"},
              "event": "on_chain_stream",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"output": "olleh"},
              "event": "on_chain_end",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
      ]
      ```
  
  ```python title="Dispatch custom event"
  from langchain_core.callbacks.manager import (
      adispatch_custom_event,
  )
  from langchain_core.runnables import RunnableLambda, RunnableConfig
  import asyncio
  
  
  async def slow_thing(some_input: str, config: RunnableConfig) -> str:
      """Do something that takes a long time."""
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 1 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 2 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      return "Done"
  
  slow_thing = RunnableLambda(slow_thing)
  
  async for event in slow_thing.astream_events("some_input", version="v2"):
      print(event)
  ```
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      version: The version of the schema to use, either `'v2'` or `'v1'`.
  
          Users should use `'v2'`.
  
          `'v1'` is for backwards compatibility and will be deprecated
          in `0.4.0`.
  
          No default will be assigned until the API is stabilized.
          custom events will only be surfaced in `'v2'`.
      include_names: Only include events from `Runnable` objects with matching names.
      include_types: Only include events from `Runnable` objects with matching types.
      include_tags: Only include events from `Runnable` objects with matching tags.
      exclude_names: Exclude events from `Runnable` objects with matching names.
      exclude_types: Exclude events from `Runnable` objects with matching types.
      exclude_tags: Exclude events from `Runnable` objects with matching tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
          These will be passed to `astream_log` as this implementation
          of `astream_events` is built on top of `astream_log`.
  
  Yields:
      An async stream of `StreamEvent`.
  
  Raises:
      NotImplementedError: If the version is not `'v1'` or `'v2'`.
##### `astream_log(self, input: 'Any', config: 'RunnableConfig | None' = None, *, diff: 'bool' = True, with_streamed_output_list: 'bool' = True, include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[RunLogPatch] | AsyncIterator[RunLog]'`
  Stream all output from a `Runnable`, as reported to the callback system.
  
  This includes all inner runs of LLMs, Retrievers, Tools, etc.
  
  Output is streamed as Log objects, which include a list of
  Jsonpatch ops that describe how the state of the run has changed in each
  step, and the final state of the run.
  
  The Jsonpatch ops can be applied in order to construct state.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      diff: Whether to yield diffs between each step or the current state.
      with_streamed_output_list: Whether to yield the `streamed_output` list.
      include_names: Only include logs with these names.
      include_types: Only include logs with these types.
      include_tags: Only include logs with these tags.
      exclude_names: Exclude logs with these names.
      exclude_types: Exclude logs with these types.
      exclude_tags: Exclude logs with these tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A `RunLogPatch` or `RunLog` object.
##### `atransform(self, input: 'AsyncIterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'AsyncIterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of atransform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An async iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.AsyncIterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[+Output]'}
##### `attach_branch(self, start: 'str', name: 'str', branch: 'BranchSpec', *, with_reader: 'bool' = True) -> 'None'`
*类型提示*: {'start': "<class 'str'>", 'name': "<class 'str'>", 'branch': "<class 'langgraph.graph._branch.BranchSpec'>", 'with_reader': "<class 'bool'>", 'return': "<class 'NoneType'>"}
##### `attach_edge(self, starts: 'str | Sequence[str]', end: 'str') -> 'None'`
*类型提示*: {'starts': 'str | collections.abc.Sequence[str]', 'end': "<class 'str'>", 'return': "<class 'NoneType'>"}
##### `attach_node(self, key: 'str', node: 'StateNodeSpec[Any, ContextT] | None') -> 'None'`
*类型提示*: {'key': "<class 'str'>", 'node': 'typing.Optional[langgraph.graph._node.StateNodeSpec[typing.Any, ~ContextT]]', 'return': "<class 'NoneType'>"}
##### `aupdate_state(self, config: 'RunnableConfig', values: 'dict[str, Any] | Any', as_node: 'str | None' = None, task_id: 'str | None' = None) -> 'RunnableConfig'`
  Asynchronously update the state of the graph with the given values, as if they came from
  node `as_node`. If `as_node` is not provided, it will be set to the last node
  that updated the state, if not ambiguous.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'values': 'dict[str, typing.Any] | typing.Any', 'as_node': 'str | None', 'task_id': 'str | None', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `batch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs invoke in parallel using a thread pool executor.
  
  The default implementation of batch works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`. The config supports
          standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work
          to do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `batch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'Iterator[tuple[int, Output | Exception]]'`
  Run `invoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      Tuples of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `bind(self, **kwargs: 'Any') -> 'Runnable[Input, Output]'`
  Bind arguments to a `Runnable`, returning a new `Runnable`.
  
  Useful when a `Runnable` in a chain requires an argument that is not
  in the output of the previous `Runnable` or included in the user input.
  
  Args:
      **kwargs: The arguments to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the arguments bound.
  
  Example:
      ```python
      from langchain_ollama import ChatOllama
      from langchain_core.output_parsers import StrOutputParser
  
      model = ChatOllama(model="llama3.1")
  
      # Without bind
      chain = model | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two three four five.'
  
      # With bind
      chain = model.bind(stop=["three"]) | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two'
      ```
*类型提示*: {'kwargs': 'typing.Any', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}
##### `bulk_update_state(self, config: 'RunnableConfig', supersteps: 'Sequence[Sequence[StateUpdate]]') -> 'RunnableConfig'`
  Apply updates to the graph state in bulk. Requires a checkpointer to be set.
  
  Args:
      config: The config to apply the updates to.
      supersteps: A list of supersteps, each including a list of updates to apply sequentially to a graph state.
  
          Each update is a tuple of the form `(values, as_node, task_id)` where `task_id` is optional.
  
  Raises:
      ValueError: If no checkpointer is set or no updates are provided.
      InvalidUpdateError: If an invalid update is provided.
  
  Returns:
      RunnableConfig: The updated config.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'supersteps': 'collections.abc.Sequence[collections.abc.Sequence[langgraph.types.StateUpdate]]', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `clear_cache(self, nodes: 'Sequence[str] | None' = None) -> 'None'`
Clear the cache for the given nodes.
*类型提示*: {'nodes': 'collections.abc.Sequence[str] | None', 'return': "<class 'NoneType'>"}
##### `config_schema(self, *, include: 'Sequence[str] | None' = None) -> 'type[BaseModel]'`
  The type of config this `Runnable` accepts specified as a Pydantic model.
  
  To mark a field as configurable, see the `configurable_fields`
  and `configurable_alternatives` methods.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A Pydantic model that can be used to validate config.
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `copy(self, update: 'dict[str, Any] | None' = None) -> 'Self'`
*类型提示*: {'update': 'dict[str, typing.Any] | None', 'return': 'typing.Self'}
##### `get_config_jsonschema(self, *, include: 'Sequence[str] | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the config of the `Runnable`.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A JSON schema that represents the config of the `Runnable`.
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'dict[str, typing.Any]'}
##### `get_context_jsonschema(self) -> 'dict[str, Any] | None'`
*类型提示*: {'return': 'dict[str, typing.Any] | None'}
##### `get_graph(self, config: 'RunnableConfig | None' = None, *, xray: 'int | bool' = False) -> 'Graph'`
Return a drawable representation of the computation graph.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'xray': 'int | bool', 'return': "<class 'langchain_core.runnables.graph.Graph'>"}
##### `get_input_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the input to the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the input to the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_input_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_input_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate input to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic input schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an input schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate input.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_name(self, suffix: 'str | None' = None, *, name: 'str | None' = None) -> 'str'`
  Get the name of the `Runnable`.
  
  Args:
      suffix: An optional suffix to append to the name.
      name: An optional name to use instead of the `Runnable`'s name.
  
  Returns:
      The name of the `Runnable`.
*类型提示*: {'suffix': 'str | None', 'name': 'str | None', 'return': "<class 'str'>"}
##### `get_output_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the output of the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the output of the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_output_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_output_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate output to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic output schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an output schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate output.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_prompts(self, config: 'RunnableConfig | None' = None) -> 'list[BasePromptTemplate]'`
Return a list of prompts used by this `Runnable`.
##### `get_state(self, config: 'RunnableConfig', *, subgraphs: 'bool' = False) -> 'StateSnapshot'`
Get the current state of the graph.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'subgraphs': "<class 'bool'>", 'return': "<class 'langgraph.types.StateSnapshot'>"}
##### `get_state_history(self, config: 'RunnableConfig', *, filter: 'dict[str, Any] | None' = None, before: 'RunnableConfig | None' = None, limit: 'int | None' = None) -> 'Iterator[StateSnapshot]'`
Get the history of the state of the graph.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'filter': 'dict[str, typing.Any] | None', 'before': 'langchain_core.runnables.config.RunnableConfig | None', 'limit': 'int | None', 'return': 'collections.abc.Iterator[langgraph.types.StateSnapshot]'}
##### `get_subgraphs(self, *, namespace: 'str | None' = None, recurse: 'bool' = False) -> 'Iterator[tuple[str, PregelProtocol]]'`
  Get the subgraphs of the graph.
  
  Args:
      namespace: The namespace to filter the subgraphs by.
      recurse: Whether to recurse into the subgraphs.
          If `False`, only the immediate subgraphs will be returned.
  
  Returns:
      An iterator of the `(namespace, subgraph)` pairs.
*类型提示*: {'namespace': 'str | None', 'recurse': "<class 'bool'>", 'return': 'collections.abc.Iterator[tuple[str, langgraph.pregel.protocol.PregelProtocol]]'}
##### `invoke(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, stream_mode: 'StreamMode' = 'values', print_mode: 'StreamMode | Sequence[StreamMode]' = (), output_keys: 'str | Sequence[str] | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None, durability: 'Durability | None' = None, **kwargs: 'Any') -> 'dict[str, Any] | Any'`
  Run the graph with a single input and config.
  
  Args:
      input: The input data for the graph. It can be a dictionary or any other type.
      config: The configuration for the graph run.
      context: The static context to use for the run.
          !!! version-added "Added in version 0.6.0"
      stream_mode: The stream mode for the graph run.
      print_mode: Accepts the same values as `stream_mode`, but only prints the output to the console, for debugging purposes.
  
          Does not affect the output of the graph in any way.
      output_keys: The output keys to retrieve from the graph run.
      interrupt_before: The nodes to interrupt the graph run before.
      interrupt_after: The nodes to interrupt the graph run after.
      durability: The durability mode for the graph execution, defaults to `"async"`.
  
          Options are:
  
          - `"sync"`: Changes are persisted synchronously before the next step starts.
          - `"async"`: Changes are persisted asynchronously while the next step executes.
          - `"exit"`: Changes are persisted only when the graph exits.
      **kwargs: Additional keyword arguments to pass to the graph run.
  
  Returns:
      The output of the graph run. If `stream_mode` is `"values"`, it returns the latest output.
      If `stream_mode` is not `"values"`, it returns a list of output chunks.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'stream_mode': "typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']", 'print_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']]]", 'output_keys': 'str | collections.abc.Sequence[str] | None', 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'durability': "typing.Optional[typing.Literal['sync', 'async', 'exit']]", 'kwargs': 'typing.Any', 'return': 'dict[str, typing.Any] | typing.Any'}
##### `map(self) -> 'Runnable[list[Input], list[Output]]'`
  Return a new `Runnable` that maps a list of inputs to a list of outputs.
  
  Calls `invoke` with each input.
  
  Returns:
      A new `Runnable` that maps a list of inputs to a list of outputs.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def _lambda(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(_lambda)
      print(runnable.map().invoke([1, 2, 3]))  # [2, 3, 4]
      ```
*类型提示*: {'return': 'langchain_core.runnables.base.Runnable[list[-Input], list[+Output]]'}
##### `pick(self, keys: 'str | list[str]') -> 'RunnableSerializable[Any, Any]'`
  Pick keys from the output `dict` of this `Runnable`.
  
  !!! example "Pick a single key"
  
      ```python
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
      chain = RunnableMap(str=as_str, json=as_json)
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3]}
  
      json_only_chain = chain.pick("json")
      json_only_chain.invoke("[1, 2, 3]")
      # -> [1, 2, 3]
      ```
  
  !!! example "Pick a list of keys"
  
      ```python
      from typing import Any
  
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
  
  
      def as_bytes(x: Any) -> bytes:
          return bytes(x, "utf-8")
  
  
      chain = RunnableMap(
          str=as_str, json=as_json, bytes=RunnableLambda(as_bytes)
      )
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
  
      json_and_bytes_chain = chain.pick(["json", "bytes"])
      json_and_bytes_chain.invoke("[1, 2, 3]")
      # -> {"json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
      ```
  
  Args:
      keys: A key or list of keys to pick from the output dict.
  
  Returns:
      a new `Runnable`.
*类型提示*: {'keys': 'str | list[str]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `pipe(self, *others: 'Runnable[Any, Other] | Callable[[Any], Other]', name: 'str | None' = None) -> 'RunnableSerializable[Input, Other]'`
  Pipe `Runnable` objects.
  
  Compose this `Runnable` with `Runnable`-like objects to make a
  `RunnableSequence`.
  
  Equivalent to `RunnableSequence(self, *others)` or `self | others[0] | ...`
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      def mul_two(x: int) -> int:
          return x * 2
  
  
      runnable_1 = RunnableLambda(add_one)
      runnable_2 = RunnableLambda(mul_two)
      sequence = runnable_1.pipe(runnable_2)
      # Or equivalently:
      # sequence = runnable_1 | runnable_2
      # sequence = RunnableSequence(first=runnable_1, last=runnable_2)
      sequence.invoke(1)
      await sequence.ainvoke(1)
      # -> 4
  
      sequence.batch([1, 2, 3])
      await sequence.abatch([1, 2, 3])
      # -> [4, 6, 8]
      ```
  
  Args:
      *others: Other `Runnable` or `Runnable`-like objects to compose
      name: An optional name for the resulting `RunnableSequence`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'others': 'typing.Union[langchain_core.runnables.base.Runnable[typing.Any, ~Other], collections.abc.Callable[[typing.Any], ~Other]]', 'name': 'str | None', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[TypeVar, TypeVar]'>"}
##### `stream(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, stream_mode: 'StreamMode | Sequence[StreamMode] | None' = None, print_mode: 'StreamMode | Sequence[StreamMode]' = (), output_keys: 'str | Sequence[str] | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None, durability: 'Durability | None' = None, subgraphs: 'bool' = False, debug: 'bool | None' = None, **kwargs: 'Unpack[DeprecatedKwargs]') -> 'Iterator[dict[str, Any] | Any]'`
  Stream graph steps for a single input.
  
  Args:
      input: The input to the graph.
      config: The configuration to use for the run.
      context: The static context to use for the run.
          !!! version-added "Added in version 0.6.0"
      stream_mode: The mode to stream output, defaults to `self.stream_mode`.
  
          Options are:
  
          - `"values"`: Emit all values in the state after each step, including interrupts.
              When used with functional API, values are emitted once at the end of the workflow.
          - `"updates"`: Emit only the node or task names and updates returned by the nodes or tasks after each step.
              If multiple updates are made in the same step (e.g. multiple nodes are run) then those updates are emitted separately.
          - `"custom"`: Emit custom data from inside nodes or tasks using `StreamWriter`.
          - `"messages"`: Emit LLM messages token-by-token together with metadata for any LLM invocations inside nodes or tasks.
              - Will be emitted as 2-tuples `(LLM token, metadata)`.
          - `"checkpoints"`: Emit an event when a checkpoint is created, in the same format as returned by `get_state()`.
          - `"tasks"`: Emit events when tasks start and finish, including their results and errors.
          - `"debug"`: Emit debug events with as much information as possible for each step.
  
          You can pass a list as the `stream_mode` parameter to stream multiple modes at once.
          The streamed outputs will be tuples of `(mode, data)`.
  
          See [LangGraph streaming guide](https://docs.langchain.com/oss/python/langgraph/streaming) for more details.
      print_mode: Accepts the same values as `stream_mode`, but only prints the output to the console, for debugging purposes.
  
          Does not affect the output of the graph in any way.
      output_keys: The keys to stream, defaults to all non-context channels.
      interrupt_before: Nodes to interrupt before, defaults to all nodes in the graph.
      interrupt_after: Nodes to interrupt after, defaults to all nodes in the graph.
      durability: The durability mode for the graph execution, defaults to `"async"`.
  
          Options are:
  
          - `"sync"`: Changes are persisted synchronously before the next step starts.
          - `"async"`: Changes are persisted asynchronously while the next step executes.
          - `"exit"`: Changes are persisted only when the graph exits.
      subgraphs: Whether to stream events from inside subgraphs, defaults to `False`.
  
          If `True`, the events will be emitted as tuples `(namespace, data)`,
          or `(namespace, mode, data)` if `stream_mode` is a list,
          where `namespace` is a tuple with the path to the node where a subgraph is invoked,
          e.g. `("parent_node:<task_id>", "child_node:<task_id>")`.
  
          See [LangGraph streaming guide](https://docs.langchain.com/oss/python/langgraph/streaming) for more details.
  
  Yields:
      The output of each step in the graph. The output shape depends on the `stream_mode`.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'stream_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']], NoneType]", 'print_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']]]", 'output_keys': 'str | collections.abc.Sequence[str] | None', 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'durability': "typing.Optional[typing.Literal['sync', 'async', 'exit']]", 'subgraphs': "<class 'bool'>", 'debug': 'bool | None', 'kwargs': 'typing.Unpack[langgraph._internal._typing.DeprecatedKwargs]', 'return': 'collections.abc.Iterator[dict[str, typing.Any] | typing.Any]'}
##### `transform(self, input: 'Iterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'Iterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of transform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.Iterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[+Output]'}
##### `update_state(self, config: 'RunnableConfig', values: 'dict[str, Any] | Any | None', as_node: 'str | None' = None, task_id: 'str | None' = None) -> 'RunnableConfig'`
  Update the state of the graph with the given values, as if they came from
  node `as_node`. If `as_node` is not provided, it will be set to the last node
  that updated the state, if not ambiguous.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'values': 'dict[str, typing.Any] | typing.Any | None', 'as_node': 'str | None', 'task_id': 'str | None', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `validate(self) -> 'Self'`
*类型提示*: {'return': 'typing.Self'}
##### `with_alisteners(self, *, on_start: 'AsyncListener | None' = None, on_end: 'AsyncListener | None' = None, on_error: 'AsyncListener | None' = None) -> 'Runnable[Input, Output]'`
  Bind async lifecycle listeners to a `Runnable`.
  
  Returns a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called asynchronously before the `Runnable` starts running,
          with the `Run` object.
      on_end: Called asynchronously after the `Runnable` finishes running,
          with the `Run` object.
      on_error: Called asynchronously if the `Runnable` throws an error,
          with the `Run` object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda, Runnable
      from datetime import datetime, timezone
      import time
      import asyncio
  
  
      def format_t(timestamp: float) -> str:
          return datetime.fromtimestamp(timestamp, tz=timezone.utc).isoformat()
  
  
      async def test_runnable(time_to_sleep: int):
          print(f"Runnable[{time_to_sleep}s]: starts at {format_t(time.time())}")
          await asyncio.sleep(time_to_sleep)
          print(f"Runnable[{time_to_sleep}s]: ends at {format_t(time.time())}")
  
  
      async def fn_start(run_obj: Runnable):
          print(f"on start callback starts at {format_t(time.time())}")
          await asyncio.sleep(3)
          print(f"on start callback ends at {format_t(time.time())}")
  
  
      async def fn_end(run_obj: Runnable):
          print(f"on end callback starts at {format_t(time.time())}")
          await asyncio.sleep(2)
          print(f"on end callback ends at {format_t(time.time())}")
  
  
      runnable = RunnableLambda(test_runnable).with_alisteners(
          on_start=fn_start, on_end=fn_end
      )
  
  
      async def concurrent_runs():
          await asyncio.gather(runnable.ainvoke(2), runnable.ainvoke(3))
  
  
      asyncio.run(concurrent_runs())
      # Result:
      # on start callback starts at 2025-03-01T07:05:22.875378+00:00
      # on start callback starts at 2025-03-01T07:05:22.875495+00:00
      # on start callback ends at 2025-03-01T07:05:25.878862+00:00
      # on start callback ends at 2025-03-01T07:05:25.878947+00:00
      # Runnable[2s]: starts at 2025-03-01T07:05:25.879392+00:00
      # Runnable[3s]: starts at 2025-03-01T07:05:25.879804+00:00
      # Runnable[2s]: ends at 2025-03-01T07:05:27.881998+00:00
      # on end callback starts at 2025-03-01T07:05:27.882360+00:00
      # Runnable[3s]: ends at 2025-03-01T07:05:28.881737+00:00
      # on end callback starts at 2025-03-01T07:05:28.882428+00:00
      # on end callback ends at 2025-03-01T07:05:29.883893+00:00
      # on end callback ends at 2025-03-01T07:05:30.884831+00:00
      ```
##### `with_config(self, config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Self'`
Create a copy of the Pregel object with an updated config.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'typing.Self'}
##### `with_fallbacks(self, fallbacks: 'Sequence[Runnable[Input, Output]]', *, exceptions_to_handle: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), exception_key: 'str | None' = None) -> 'RunnableWithFallbacksT[Input, Output]'`
  Add fallbacks to a `Runnable`, returning a new `Runnable`.
  
  The new `Runnable` will try the original `Runnable`, and then each fallback
  in order, upon failures.
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
  
  Example:
      ```python
      from typing import Iterator
  
      from langchain_core.runnables import RunnableGenerator
  
  
      def _generate_immediate_error(input: Iterator) -> Iterator[str]:
          raise ValueError()
          yield ""
  
  
      def _generate(input: Iterator) -> Iterator[str]:
          yield from "foo bar"
  
  
      runnable = RunnableGenerator(_generate_immediate_error).with_fallbacks(
          [RunnableGenerator(_generate)]
      )
      print("".join(runnable.stream({})))  # foo bar
      ```
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
##### `with_listeners(self, *, on_start: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_end: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_error: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None) -> 'Runnable[Input, Output]'`
  Bind lifecycle listeners to a `Runnable`, returning a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called before the `Runnable` starts running, with the `Run`
          object.
      on_end: Called after the `Runnable` finishes running, with the `Run`
          object.
      on_error: Called if the `Runnable` throws an error, with the `Run`
          object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
      from langchain_core.tracers.schemas import Run
  
      import time
  
  
      def test_runnable(time_to_sleep: int):
          time.sleep(time_to_sleep)
  
  
      def fn_start(run_obj: Run):
          print("start_time:", run_obj.start_time)
  
  
      def fn_end(run_obj: Run):
          print("end_time:", run_obj.end_time)
  
  
      chain = RunnableLambda(test_runnable).with_listeners(
          on_start=fn_start, on_end=fn_end
      )
      chain.invoke(2)
      ```
##### `with_retry(self, *, retry_if_exception_type: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), wait_exponential_jitter: 'bool' = True, exponential_jitter_params: 'ExponentialJitterParams | None' = None, stop_after_attempt: 'int' = 3) -> 'Runnable[Input, Output]'`
  Create a new `Runnable` that retries the original `Runnable` on exceptions.
  
  Args:
      retry_if_exception_type: A tuple of exception types to retry on.
      wait_exponential_jitter: Whether to add jitter to the wait
          time between retries.
      stop_after_attempt: The maximum number of attempts to make before
          giving up.
      exponential_jitter_params: Parameters for
          `tenacity.wait_exponential_jitter`. Namely: `initial`, `max`,
          `exp_base`, and `jitter` (all `float` values).
  
  Returns:
      A new `Runnable` that retries the original `Runnable` on exceptions.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
      count = 0
  
  
      def _lambda(x: int) -> None:
          global count
          count = count + 1
          if x == 1:
              raise ValueError("x is 1")
          else:
              pass
  
  
      runnable = RunnableLambda(_lambda)
      try:
          runnable.with_retry(
              stop_after_attempt=2,
              retry_if_exception_type=(ValueError,),
          ).invoke(1)
      except ValueError:
          pass
  
      assert count == 2
      ```
##### `with_types(self, *, input_type: 'type[Input] | None' = None, output_type: 'type[Output] | None' = None) -> 'Runnable[Input, Output]'`
  Bind input and output types to a `Runnable`, returning a new `Runnable`.
  
  Args:
      input_type: The input type to bind to the `Runnable`.
      output_type: The output type to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the types bound.
*类型提示*: {'input_type': 'type[-Input] | None', 'output_type': 'type[+Output] | None', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}

######## 类: `StateGraph`(Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/graph/state.py`

**描述**:
  A graph whose nodes communicate by reading and writing to a shared state.
  
  The signature of each node is `State -> Partial<State>`.
  
  Each state key can optionally be annotated with a reducer function that
  will be used to aggregate the values of that key received from multiple nodes.
  The signature of a reducer function is `(Value, Value) -> Value`.
  
  !!! warning
  
      `StateGraph` is a builder class and cannot be used directly for execution.
      You must first call `.compile()` to create an executable graph that supports
      methods like `invoke()`, `stream()`, `astream()`, and `ainvoke()`. See the
      `CompiledStateGraph` documentation for more details.
  
  Args:
      state_schema: The schema class that defines the state.
      context_schema: The schema class that defines the runtime context.
  
          Use this to expose immutable context data to your nodes, like `user_id`, `db_conn`, etc.
      input_schema: The schema class that defines the input to the graph.
      output_schema: The schema class that defines the output from the graph.
  
  !!! warning "`config_schema` Deprecated"
      The `config_schema` parameter is deprecated in v0.6.0 and support will be removed in v2.0.0.
      Please use `context_schema` instead to specify the schema for run-scoped context.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableConfig
      from typing_extensions import Annotated, TypedDict
      from langgraph.checkpoint.memory import InMemorySaver
      from langgraph.graph import StateGraph
      from langgraph.runtime import Runtime
  
  
      def reducer(a: list, b: int | None) -> list:
          if b is not None:
              return a + [b]
          return a
  
  
      class State(TypedDict):
          x: Annotated[list, reducer]
  
  
      class Context(TypedDict):
          r: float
  
  
      graph = StateGraph(state_schema=State, context_schema=Context)
  
  
      def node(state: State, runtime: Runtime[Context]) -> dict:
          r = runtime.context.get("r", 1.0)
          x = state["x"][-1]
          next_value = x * r * (1 - x)
          return {"x": next_value}
  
  
      graph.add_node("A", node)
      graph.set_entry_point("A")
      graph.set_finish_point("A")
      compiled = graph.compile()
  
      step1 = compiled.invoke({"x": 0.5}, context={"r": 3.0})
      # {'x': [0.5, 0.75]}
      ```

**方法**:
##### `add_conditional_edges(self, source: 'str', path: 'Callable[..., Hashable | Sequence[Hashable]] | Callable[..., Awaitable[Hashable | Sequence[Hashable]]] | Runnable[Any, Hashable | Sequence[Hashable]]', path_map: 'dict[Hashable, str] | list[str] | None' = None) -> 'Self'`
  Add a conditional edge from the starting node to any number of destination nodes.
  
  Args:
      source: The starting node. This conditional edge will run when
          exiting this node.
      path: The callable that determines the next node or nodes.
  
          If not specifying `path_map` it should return one or more nodes.
  
          If it returns `'END'`, the graph will stop execution.
      path_map: Optional mapping of paths to node names.
  
          If omitted the paths returned by `path` should be node names.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
  
  !!! warning
      Without type hints on the `path` function's return value (e.g., `-> Literal["foo", "__end__"]:`)
      or a path_map, the graph visualization assumes the edge could transition to any node in the graph.
*类型提示*: {'source': "<class 'str'>", 'path': 'typing.Union[collections.abc.Callable[..., collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]], collections.abc.Callable[..., collections.abc.Awaitable[collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]], langchain_core.runnables.base.Runnable[typing.Any, collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]]', 'path_map': 'dict[collections.abc.Hashable, str] | list[str] | None', 'return': 'typing.Self'}
##### `add_edge(self, start_key: 'str | list[str]', end_key: 'str') -> 'Self'`
  Add a directed edge from the start node (or list of start nodes) to the end node.
  
  When a single start node is provided, the graph will wait for that node to complete
  before executing the end node. When multiple start nodes are provided,
  the graph will wait for ALL of the start nodes to complete before executing the end node.
  
  Args:
      start_key: The key(s) of the start node(s) of the edge.
      end_key: The key of the end node of the edge.
  
  Raises:
      ValueError: If the start key is `'END'` or if the start key or end key is not present in the graph.
  
  Returns:
      Self: The instance of the `StateGraph`, allowing for method chaining.
*类型提示*: {'start_key': 'str | list[str]', 'end_key': "<class 'str'>", 'return': 'typing.Self'}
##### `add_node(self, node: 'str | StateNode[NodeInputT, ContextT]', action: 'StateNode[NodeInputT, ContextT] | None' = None, *, defer: 'bool' = False, metadata: 'dict[str, Any] | None' = None, input_schema: 'type[NodeInputT] | None' = None, retry_policy: 'RetryPolicy | Sequence[RetryPolicy] | None' = None, cache_policy: 'CachePolicy | None' = None, destinations: 'dict[str, str] | tuple[str, ...] | None' = None, **kwargs: 'Unpack[DeprecatedKwargs]') -> 'Self'`
  Add a new node to the `StateGraph`.
  
  Args:
      node: The function or runnable this node will run.
  
          If a string is provided, it will be used as the node name, and action will be used as the function or runnable.
      action: The action associated with the node.
          Will be used as the node function or runnable if `node` is a string (node name).
      defer: Whether to defer the execution of the node until the run is about to end.
      metadata: The metadata associated with the node.
      input_schema: The input schema for the node. (Default: the graph's state schema)
      retry_policy: The retry policy for the node.
  
          If a sequence is provided, the first matching policy will be applied.
      cache_policy: The cache policy for the node.
      destinations: Destinations that indicate where a node can route to.
  
          Useful for edgeless graphs with nodes that return `Command` objects.
  
          If a `dict` is provided, the keys will be used as the target node names and the values will be used as the labels for the edges.
  
          If a `tuple` is provided, the values will be used as the target node names.
  
          !!! note
  
              This is only used for graph rendering and doesn't have any effect on the graph execution.
  
  Example:
      ```python
      from typing_extensions import TypedDict
  
      from langchain_core.runnables import RunnableConfig
      from langgraph.graph import START, StateGraph
  
  
      class State(TypedDict):
          x: int
  
  
      def my_node(state: State, config: RunnableConfig) -> State:
          return {"x": state["x"] + 1}
  
  
      builder = StateGraph(State)
      builder.add_node(my_node)  # node name will be 'my_node'
      builder.add_edge(START, "my_node")
      graph = builder.compile()
      graph.invoke({"x": 1})
      # {'x': 2}
      ```
  
  Example: Customize the name:
      ```python
      builder = StateGraph(State)
      builder.add_node("my_fair_node", my_node)
      builder.add_edge(START, "my_fair_node")
      graph = builder.compile()
      graph.invoke({"x": 1})
      # {'x': 2}
      ```
  
  Returns:
      Self: The instance of the `StateGraph`, allowing for method chaining.
*类型提示*: {'node': 'typing.Union[str, langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any]]', 'action': 'typing.Union[langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any], NoneType]', 'defer': "<class 'bool'>", 'metadata': 'dict[str, typing.Any] | None', 'input_schema': 'type[~NodeInputT] | None', 'retry_policy': 'langgraph.types.RetryPolicy | collections.abc.Sequence[langgraph.types.RetryPolicy] | None', 'cache_policy': 'langgraph.types.CachePolicy | None', 'destinations': 'dict[str, str] | tuple[str, ...] | None', 'kwargs': 'typing.Unpack[langgraph._internal._typing.DeprecatedKwargs]', 'return': 'typing.Self'}
##### `add_sequence(self, nodes: 'Sequence[StateNode[NodeInputT, ContextT] | tuple[str, StateNode[NodeInputT, ContextT]]]') -> 'Self'`
  Add a sequence of nodes that will be executed in the provided order.
  
  Args:
      nodes: A sequence of `StateNode` (callables that accept a `state` arg) or `(name, StateNode)` tuples.
  
          If no names are provided, the name will be inferred from the node object (e.g. a `Runnable` or a `Callable` name).
  
          Each node will be executed in the order provided.
  
  Raises:
      ValueError: If the sequence is empty.
      ValueError: If the sequence contains duplicate node names.
  
  Returns:
      Self: The instance of the `StateGraph`, allowing for method chaining.
*类型提示*: {'nodes': 'collections.abc.Sequence[typing.Union[langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any], tuple[str, typing.Union[langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any]]]]]', 'return': 'typing.Self'}
##### `compile(self, checkpointer: 'Checkpointer' = None, *, cache: 'BaseCache | None' = None, store: 'BaseStore | None' = None, interrupt_before: 'All | list[str] | None' = None, interrupt_after: 'All | list[str] | None' = None, debug: 'bool' = False, name: 'str | None' = None) -> 'CompiledStateGraph[StateT, ContextT, InputT, OutputT]'`
  Compiles the `StateGraph` into a `CompiledStateGraph` object.
  
  The compiled graph implements the `Runnable` interface and can be invoked,
  streamed, batched, and run asynchronously.
  
  Args:
      checkpointer: A checkpoint saver object or flag.
  
          If provided, this `Checkpointer` serves as a fully versioned "short-term memory" for the graph,
          allowing it to be paused, resumed, and replayed from any point.
  
          If `None`, it may inherit the parent graph's checkpointer when used as a subgraph.
  
          If `False`, it will not use or inherit any checkpointer.
      interrupt_before: An optional list of node names to interrupt before.
      interrupt_after: An optional list of node names to interrupt after.
      debug: A flag indicating whether to enable debug mode.
      name: The name to use for the compiled graph.
  
  Returns:
      CompiledStateGraph: The compiled `StateGraph`.
*类型提示*: {'checkpointer': 'None | bool | langgraph.checkpoint.base.BaseCheckpointSaver', 'cache': 'langgraph.cache.base.BaseCache | None', 'store': 'langgraph.store.base.BaseStore | None', 'interrupt_before': "typing.Union[typing.Literal['*'], list[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], list[str], NoneType]", 'debug': "<class 'bool'>", 'name': 'str | None', 'return': 'langgraph.graph.state.CompiledStateGraph[~StateT, ~ContextT, ~InputT, ~OutputT]'}
##### `set_conditional_entry_point(self, path: 'Callable[..., Hashable | Sequence[Hashable]] | Callable[..., Awaitable[Hashable | Sequence[Hashable]]] | Runnable[Any, Hashable | Sequence[Hashable]]', path_map: 'dict[Hashable, str] | list[str] | None' = None) -> 'Self'`
  Sets a conditional entry point in the graph.
  
  Args:
      path: The callable that determines the next node or nodes.
  
          If not specifying `path_map` it should return one or more nodes.
  
          If it returns END, the graph will stop execution.
      path_map: Optional mapping of paths to node names.
  
          If omitted the paths returned by `path` should be node names.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
*类型提示*: {'path': 'typing.Union[collections.abc.Callable[..., collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]], collections.abc.Callable[..., collections.abc.Awaitable[collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]], langchain_core.runnables.base.Runnable[typing.Any, collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]]', 'path_map': 'dict[collections.abc.Hashable, str] | list[str] | None', 'return': 'typing.Self'}
##### `set_entry_point(self, key: 'str') -> 'Self'`
  Specifies the first node to be called in the graph.
  
  Equivalent to calling `add_edge(START, key)`.
  
  Parameters:
      key (str): The key of the node to set as the entry point.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
*类型提示*: {'key': "<class 'str'>", 'return': 'typing.Self'}
##### `set_finish_point(self, key: 'str') -> 'Self'`
  Marks a node as a finish point of the graph.
  
  If the graph reaches this node, it will cease execution.
  
  Parameters:
      key (str): The key of the node to set as the finish point.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
*类型提示*: {'key': "<class 'str'>", 'return': 'typing.Self'}
##### `validate(self, interrupt: 'Sequence[str] | None' = None) -> 'Self'`
*类型提示*: {'interrupt': 'collections.abc.Sequence[str] | None', 'return': 'typing.Self'}


## 类
###### 类: `MessageGraph`(StateGraph)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/graph/message.py`

**描述**:
  A StateGraph where every node receives a list of messages as input and returns one or more messages as output.
  
  MessageGraph is a subclass of StateGraph whose entire state is a single, append-only* list of messages.
  Each node in a MessageGraph takes a list of messages as input and returns zero or more
  messages as output. The `add_messages` function is used to merge the output messages from each node
  into the existing list of messages in the graph's state.
  
  Examples:
      ```pycon
      >>> from langgraph.graph.message import MessageGraph
      ...
      >>> builder = MessageGraph()
      >>> builder.add_node("chatbot", lambda state: [("assistant", "Hello!")])
      >>> builder.set_entry_point("chatbot")
      >>> builder.set_finish_point("chatbot")
      >>> builder.compile().invoke([("user", "Hi there.")])
      [HumanMessage(content="Hi there.", id='...'), AIMessage(content="Hello!", id='...')]
      ```
  
      ```pycon
      >>> from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
      >>> from langgraph.graph.message import MessageGraph
      ...
      >>> builder = MessageGraph()
      >>> builder.add_node(
      ...     "chatbot",
      ...     lambda state: [
      ...         AIMessage(
      ...             content="Hello!",
      ...             tool_calls=[{"name": "search", "id": "123", "args": {"query": "X"}}],
      ...         )
      ...     ],
      ... )
      >>> builder.add_node(
      ...     "search", lambda state: [ToolMessage(content="Searching...", tool_call_id="123")]
      ... )
      >>> builder.set_entry_point("chatbot")
      >>> builder.add_edge("chatbot", "search")
      >>> builder.set_finish_point("search")
      >>> builder.compile().invoke([HumanMessage(content="Hi there. Can you search for X?")])
      {'messages': [HumanMessage(content="Hi there. Can you search for X?", id='b8b7d8f4-7f4d-4f4d-9c1d-f8b8d8f4d9c1'),
                   AIMessage(content="Hello!", id='f4d9c1d8-8d8f-4d9c-b8b7-d8f4f4d9c1d8'),
                   ToolMessage(content="Searching...", id='d8f4f4d9-c1d8-4f4d-b8b7-d8f4f4d9c1d8', tool_call_id="123")]}
      ```

**方法**:
##### `add_conditional_edges(self, source: 'str', path: 'Callable[..., Hashable | Sequence[Hashable]] | Callable[..., Awaitable[Hashable | Sequence[Hashable]]] | Runnable[Any, Hashable | Sequence[Hashable]]', path_map: 'dict[Hashable, str] | list[str] | None' = None) -> 'Self'`
  Add a conditional edge from the starting node to any number of destination nodes.
  
  Args:
      source: The starting node. This conditional edge will run when
          exiting this node.
      path: The callable that determines the next node or nodes.
  
          If not specifying `path_map` it should return one or more nodes.
  
          If it returns `'END'`, the graph will stop execution.
      path_map: Optional mapping of paths to node names.
  
          If omitted the paths returned by `path` should be node names.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
  
  !!! warning
      Without type hints on the `path` function's return value (e.g., `-> Literal["foo", "__end__"]:`)
      or a path_map, the graph visualization assumes the edge could transition to any node in the graph.
*类型提示*: {'source': "<class 'str'>", 'path': 'typing.Union[collections.abc.Callable[..., collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]], collections.abc.Callable[..., collections.abc.Awaitable[collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]], langchain_core.runnables.base.Runnable[typing.Any, collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]]', 'path_map': 'dict[collections.abc.Hashable, str] | list[str] | None', 'return': 'typing.Self'}
##### `add_edge(self, start_key: 'str | list[str]', end_key: 'str') -> 'Self'`
  Add a directed edge from the start node (or list of start nodes) to the end node.
  
  When a single start node is provided, the graph will wait for that node to complete
  before executing the end node. When multiple start nodes are provided,
  the graph will wait for ALL of the start nodes to complete before executing the end node.
  
  Args:
      start_key: The key(s) of the start node(s) of the edge.
      end_key: The key of the end node of the edge.
  
  Raises:
      ValueError: If the start key is `'END'` or if the start key or end key is not present in the graph.
  
  Returns:
      Self: The instance of the `StateGraph`, allowing for method chaining.
*类型提示*: {'start_key': 'str | list[str]', 'end_key': "<class 'str'>", 'return': 'typing.Self'}
##### `add_node(self, node: 'str | StateNode[NodeInputT, ContextT]', action: 'StateNode[NodeInputT, ContextT] | None' = None, *, defer: 'bool' = False, metadata: 'dict[str, Any] | None' = None, input_schema: 'type[NodeInputT] | None' = None, retry_policy: 'RetryPolicy | Sequence[RetryPolicy] | None' = None, cache_policy: 'CachePolicy | None' = None, destinations: 'dict[str, str] | tuple[str, ...] | None' = None, **kwargs: 'Unpack[DeprecatedKwargs]') -> 'Self'`
  Add a new node to the `StateGraph`.
  
  Args:
      node: The function or runnable this node will run.
  
          If a string is provided, it will be used as the node name, and action will be used as the function or runnable.
      action: The action associated with the node.
          Will be used as the node function or runnable if `node` is a string (node name).
      defer: Whether to defer the execution of the node until the run is about to end.
      metadata: The metadata associated with the node.
      input_schema: The input schema for the node. (Default: the graph's state schema)
      retry_policy: The retry policy for the node.
  
          If a sequence is provided, the first matching policy will be applied.
      cache_policy: The cache policy for the node.
      destinations: Destinations that indicate where a node can route to.
  
          Useful for edgeless graphs with nodes that return `Command` objects.
  
          If a `dict` is provided, the keys will be used as the target node names and the values will be used as the labels for the edges.
  
          If a `tuple` is provided, the values will be used as the target node names.
  
          !!! note
  
              This is only used for graph rendering and doesn't have any effect on the graph execution.
  
  Example:
      ```python
      from typing_extensions import TypedDict
  
      from langchain_core.runnables import RunnableConfig
      from langgraph.graph import START, StateGraph
  
  
      class State(TypedDict):
          x: int
  
  
      def my_node(state: State, config: RunnableConfig) -> State:
          return {"x": state["x"] + 1}
  
  
      builder = StateGraph(State)
      builder.add_node(my_node)  # node name will be 'my_node'
      builder.add_edge(START, "my_node")
      graph = builder.compile()
      graph.invoke({"x": 1})
      # {'x': 2}
      ```
  
  Example: Customize the name:
      ```python
      builder = StateGraph(State)
      builder.add_node("my_fair_node", my_node)
      builder.add_edge(START, "my_fair_node")
      graph = builder.compile()
      graph.invoke({"x": 1})
      # {'x': 2}
      ```
  
  Returns:
      Self: The instance of the `StateGraph`, allowing for method chaining.
*类型提示*: {'node': 'typing.Union[str, langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any]]', 'action': 'typing.Union[langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any], NoneType]', 'defer': "<class 'bool'>", 'metadata': 'dict[str, typing.Any] | None', 'input_schema': 'type[~NodeInputT] | None', 'retry_policy': 'langgraph.types.RetryPolicy | collections.abc.Sequence[langgraph.types.RetryPolicy] | None', 'cache_policy': 'langgraph.types.CachePolicy | None', 'destinations': 'dict[str, str] | tuple[str, ...] | None', 'kwargs': 'typing.Unpack[langgraph._internal._typing.DeprecatedKwargs]', 'return': 'typing.Self'}
##### `add_sequence(self, nodes: 'Sequence[StateNode[NodeInputT, ContextT] | tuple[str, StateNode[NodeInputT, ContextT]]]') -> 'Self'`
  Add a sequence of nodes that will be executed in the provided order.
  
  Args:
      nodes: A sequence of `StateNode` (callables that accept a `state` arg) or `(name, StateNode)` tuples.
  
          If no names are provided, the name will be inferred from the node object (e.g. a `Runnable` or a `Callable` name).
  
          Each node will be executed in the order provided.
  
  Raises:
      ValueError: If the sequence is empty.
      ValueError: If the sequence contains duplicate node names.
  
  Returns:
      Self: The instance of the `StateGraph`, allowing for method chaining.
*类型提示*: {'nodes': 'collections.abc.Sequence[typing.Union[langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any], tuple[str, typing.Union[langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any]]]]]', 'return': 'typing.Self'}
##### `compile(self, checkpointer: 'Checkpointer' = None, *, cache: 'BaseCache | None' = None, store: 'BaseStore | None' = None, interrupt_before: 'All | list[str] | None' = None, interrupt_after: 'All | list[str] | None' = None, debug: 'bool' = False, name: 'str | None' = None) -> 'CompiledStateGraph[StateT, ContextT, InputT, OutputT]'`
  Compiles the `StateGraph` into a `CompiledStateGraph` object.
  
  The compiled graph implements the `Runnable` interface and can be invoked,
  streamed, batched, and run asynchronously.
  
  Args:
      checkpointer: A checkpoint saver object or flag.
  
          If provided, this `Checkpointer` serves as a fully versioned "short-term memory" for the graph,
          allowing it to be paused, resumed, and replayed from any point.
  
          If `None`, it may inherit the parent graph's checkpointer when used as a subgraph.
  
          If `False`, it will not use or inherit any checkpointer.
      interrupt_before: An optional list of node names to interrupt before.
      interrupt_after: An optional list of node names to interrupt after.
      debug: A flag indicating whether to enable debug mode.
      name: The name to use for the compiled graph.
  
  Returns:
      CompiledStateGraph: The compiled `StateGraph`.
*类型提示*: {'checkpointer': 'None | bool | langgraph.checkpoint.base.BaseCheckpointSaver', 'cache': 'langgraph.cache.base.BaseCache | None', 'store': 'langgraph.store.base.BaseStore | None', 'interrupt_before': "typing.Union[typing.Literal['*'], list[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], list[str], NoneType]", 'debug': "<class 'bool'>", 'name': 'str | None', 'return': 'langgraph.graph.state.CompiledStateGraph[~StateT, ~ContextT, ~InputT, ~OutputT]'}
##### `set_conditional_entry_point(self, path: 'Callable[..., Hashable | Sequence[Hashable]] | Callable[..., Awaitable[Hashable | Sequence[Hashable]]] | Runnable[Any, Hashable | Sequence[Hashable]]', path_map: 'dict[Hashable, str] | list[str] | None' = None) -> 'Self'`
  Sets a conditional entry point in the graph.
  
  Args:
      path: The callable that determines the next node or nodes.
  
          If not specifying `path_map` it should return one or more nodes.
  
          If it returns END, the graph will stop execution.
      path_map: Optional mapping of paths to node names.
  
          If omitted the paths returned by `path` should be node names.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
*类型提示*: {'path': 'typing.Union[collections.abc.Callable[..., collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]], collections.abc.Callable[..., collections.abc.Awaitable[collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]], langchain_core.runnables.base.Runnable[typing.Any, collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]]', 'path_map': 'dict[collections.abc.Hashable, str] | list[str] | None', 'return': 'typing.Self'}
##### `set_entry_point(self, key: 'str') -> 'Self'`
  Specifies the first node to be called in the graph.
  
  Equivalent to calling `add_edge(START, key)`.
  
  Parameters:
      key (str): The key of the node to set as the entry point.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
*类型提示*: {'key': "<class 'str'>", 'return': 'typing.Self'}
##### `set_finish_point(self, key: 'str') -> 'Self'`
  Marks a node as a finish point of the graph.
  
  If the graph reaches this node, it will cease execution.
  
  Parameters:
      key (str): The key of the node to set as the finish point.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
*类型提示*: {'key': "<class 'str'>", 'return': 'typing.Self'}
##### `validate(self, interrupt: 'Sequence[str] | None' = None) -> 'Self'`
*类型提示*: {'interrupt': 'collections.abc.Sequence[str] | None', 'return': 'typing.Self'}

###### 类: `MessagesState`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/graph/message.py`

**描述**:
  dict() -> new empty dictionary
  dict(mapping) -> new dictionary initialized from a mapping object's
      (key, value) pairs
  dict(iterable) -> new dictionary initialized as if via:
      d = {}
      for k, v in iterable:
          d[k] = v
  dict(**kwargs) -> new dictionary initialized with the name=value pairs
      in the keyword argument list.  For example:  dict(one=1, two=2)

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

###### 类: `StateGraph`(Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/graph/state.py`

**描述**:
  A graph whose nodes communicate by reading and writing to a shared state.
  
  The signature of each node is `State -> Partial<State>`.
  
  Each state key can optionally be annotated with a reducer function that
  will be used to aggregate the values of that key received from multiple nodes.
  The signature of a reducer function is `(Value, Value) -> Value`.
  
  !!! warning
  
      `StateGraph` is a builder class and cannot be used directly for execution.
      You must first call `.compile()` to create an executable graph that supports
      methods like `invoke()`, `stream()`, `astream()`, and `ainvoke()`. See the
      `CompiledStateGraph` documentation for more details.
  
  Args:
      state_schema: The schema class that defines the state.
      context_schema: The schema class that defines the runtime context.
  
          Use this to expose immutable context data to your nodes, like `user_id`, `db_conn`, etc.
      input_schema: The schema class that defines the input to the graph.
      output_schema: The schema class that defines the output from the graph.
  
  !!! warning "`config_schema` Deprecated"
      The `config_schema` parameter is deprecated in v0.6.0 and support will be removed in v2.0.0.
      Please use `context_schema` instead to specify the schema for run-scoped context.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableConfig
      from typing_extensions import Annotated, TypedDict
      from langgraph.checkpoint.memory import InMemorySaver
      from langgraph.graph import StateGraph
      from langgraph.runtime import Runtime
  
  
      def reducer(a: list, b: int | None) -> list:
          if b is not None:
              return a + [b]
          return a
  
  
      class State(TypedDict):
          x: Annotated[list, reducer]
  
  
      class Context(TypedDict):
          r: float
  
  
      graph = StateGraph(state_schema=State, context_schema=Context)
  
  
      def node(state: State, runtime: Runtime[Context]) -> dict:
          r = runtime.context.get("r", 1.0)
          x = state["x"][-1]
          next_value = x * r * (1 - x)
          return {"x": next_value}
  
  
      graph.add_node("A", node)
      graph.set_entry_point("A")
      graph.set_finish_point("A")
      compiled = graph.compile()
  
      step1 = compiled.invoke({"x": 0.5}, context={"r": 3.0})
      # {'x': [0.5, 0.75]}
      ```

**方法**:
##### `add_conditional_edges(self, source: 'str', path: 'Callable[..., Hashable | Sequence[Hashable]] | Callable[..., Awaitable[Hashable | Sequence[Hashable]]] | Runnable[Any, Hashable | Sequence[Hashable]]', path_map: 'dict[Hashable, str] | list[str] | None' = None) -> 'Self'`
  Add a conditional edge from the starting node to any number of destination nodes.
  
  Args:
      source: The starting node. This conditional edge will run when
          exiting this node.
      path: The callable that determines the next node or nodes.
  
          If not specifying `path_map` it should return one or more nodes.
  
          If it returns `'END'`, the graph will stop execution.
      path_map: Optional mapping of paths to node names.
  
          If omitted the paths returned by `path` should be node names.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
  
  !!! warning
      Without type hints on the `path` function's return value (e.g., `-> Literal["foo", "__end__"]:`)
      or a path_map, the graph visualization assumes the edge could transition to any node in the graph.
*类型提示*: {'source': "<class 'str'>", 'path': 'typing.Union[collections.abc.Callable[..., collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]], collections.abc.Callable[..., collections.abc.Awaitable[collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]], langchain_core.runnables.base.Runnable[typing.Any, collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]]', 'path_map': 'dict[collections.abc.Hashable, str] | list[str] | None', 'return': 'typing.Self'}
##### `add_edge(self, start_key: 'str | list[str]', end_key: 'str') -> 'Self'`
  Add a directed edge from the start node (or list of start nodes) to the end node.
  
  When a single start node is provided, the graph will wait for that node to complete
  before executing the end node. When multiple start nodes are provided,
  the graph will wait for ALL of the start nodes to complete before executing the end node.
  
  Args:
      start_key: The key(s) of the start node(s) of the edge.
      end_key: The key of the end node of the edge.
  
  Raises:
      ValueError: If the start key is `'END'` or if the start key or end key is not present in the graph.
  
  Returns:
      Self: The instance of the `StateGraph`, allowing for method chaining.
*类型提示*: {'start_key': 'str | list[str]', 'end_key': "<class 'str'>", 'return': 'typing.Self'}
##### `add_node(self, node: 'str | StateNode[NodeInputT, ContextT]', action: 'StateNode[NodeInputT, ContextT] | None' = None, *, defer: 'bool' = False, metadata: 'dict[str, Any] | None' = None, input_schema: 'type[NodeInputT] | None' = None, retry_policy: 'RetryPolicy | Sequence[RetryPolicy] | None' = None, cache_policy: 'CachePolicy | None' = None, destinations: 'dict[str, str] | tuple[str, ...] | None' = None, **kwargs: 'Unpack[DeprecatedKwargs]') -> 'Self'`
  Add a new node to the `StateGraph`.
  
  Args:
      node: The function or runnable this node will run.
  
          If a string is provided, it will be used as the node name, and action will be used as the function or runnable.
      action: The action associated with the node.
          Will be used as the node function or runnable if `node` is a string (node name).
      defer: Whether to defer the execution of the node until the run is about to end.
      metadata: The metadata associated with the node.
      input_schema: The input schema for the node. (Default: the graph's state schema)
      retry_policy: The retry policy for the node.
  
          If a sequence is provided, the first matching policy will be applied.
      cache_policy: The cache policy for the node.
      destinations: Destinations that indicate where a node can route to.
  
          Useful for edgeless graphs with nodes that return `Command` objects.
  
          If a `dict` is provided, the keys will be used as the target node names and the values will be used as the labels for the edges.
  
          If a `tuple` is provided, the values will be used as the target node names.
  
          !!! note
  
              This is only used for graph rendering and doesn't have any effect on the graph execution.
  
  Example:
      ```python
      from typing_extensions import TypedDict
  
      from langchain_core.runnables import RunnableConfig
      from langgraph.graph import START, StateGraph
  
  
      class State(TypedDict):
          x: int
  
  
      def my_node(state: State, config: RunnableConfig) -> State:
          return {"x": state["x"] + 1}
  
  
      builder = StateGraph(State)
      builder.add_node(my_node)  # node name will be 'my_node'
      builder.add_edge(START, "my_node")
      graph = builder.compile()
      graph.invoke({"x": 1})
      # {'x': 2}
      ```
  
  Example: Customize the name:
      ```python
      builder = StateGraph(State)
      builder.add_node("my_fair_node", my_node)
      builder.add_edge(START, "my_fair_node")
      graph = builder.compile()
      graph.invoke({"x": 1})
      # {'x': 2}
      ```
  
  Returns:
      Self: The instance of the `StateGraph`, allowing for method chaining.
*类型提示*: {'node': 'typing.Union[str, langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any]]', 'action': 'typing.Union[langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any], NoneType]', 'defer': "<class 'bool'>", 'metadata': 'dict[str, typing.Any] | None', 'input_schema': 'type[~NodeInputT] | None', 'retry_policy': 'langgraph.types.RetryPolicy | collections.abc.Sequence[langgraph.types.RetryPolicy] | None', 'cache_policy': 'langgraph.types.CachePolicy | None', 'destinations': 'dict[str, str] | tuple[str, ...] | None', 'kwargs': 'typing.Unpack[langgraph._internal._typing.DeprecatedKwargs]', 'return': 'typing.Self'}
##### `add_sequence(self, nodes: 'Sequence[StateNode[NodeInputT, ContextT] | tuple[str, StateNode[NodeInputT, ContextT]]]') -> 'Self'`
  Add a sequence of nodes that will be executed in the provided order.
  
  Args:
      nodes: A sequence of `StateNode` (callables that accept a `state` arg) or `(name, StateNode)` tuples.
  
          If no names are provided, the name will be inferred from the node object (e.g. a `Runnable` or a `Callable` name).
  
          Each node will be executed in the order provided.
  
  Raises:
      ValueError: If the sequence is empty.
      ValueError: If the sequence contains duplicate node names.
  
  Returns:
      Self: The instance of the `StateGraph`, allowing for method chaining.
*类型提示*: {'nodes': 'collections.abc.Sequence[typing.Union[langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any], tuple[str, typing.Union[langgraph.graph._node._Node[~NodeInputT], langgraph.graph._node._NodeWithConfig[~NodeInputT], langgraph.graph._node._NodeWithWriter[~NodeInputT], langgraph.graph._node._NodeWithStore[~NodeInputT], langgraph.graph._node._NodeWithWriterStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriter[~NodeInputT], langgraph.graph._node._NodeWithConfigStore[~NodeInputT], langgraph.graph._node._NodeWithConfigWriterStore[~NodeInputT], langgraph.graph._node._NodeWithRuntime[~NodeInputT, ~ContextT], langchain_core.runnables.base.Runnable[~NodeInputT, typing.Any]]]]]', 'return': 'typing.Self'}
##### `compile(self, checkpointer: 'Checkpointer' = None, *, cache: 'BaseCache | None' = None, store: 'BaseStore | None' = None, interrupt_before: 'All | list[str] | None' = None, interrupt_after: 'All | list[str] | None' = None, debug: 'bool' = False, name: 'str | None' = None) -> 'CompiledStateGraph[StateT, ContextT, InputT, OutputT]'`
  Compiles the `StateGraph` into a `CompiledStateGraph` object.
  
  The compiled graph implements the `Runnable` interface and can be invoked,
  streamed, batched, and run asynchronously.
  
  Args:
      checkpointer: A checkpoint saver object or flag.
  
          If provided, this `Checkpointer` serves as a fully versioned "short-term memory" for the graph,
          allowing it to be paused, resumed, and replayed from any point.
  
          If `None`, it may inherit the parent graph's checkpointer when used as a subgraph.
  
          If `False`, it will not use or inherit any checkpointer.
      interrupt_before: An optional list of node names to interrupt before.
      interrupt_after: An optional list of node names to interrupt after.
      debug: A flag indicating whether to enable debug mode.
      name: The name to use for the compiled graph.
  
  Returns:
      CompiledStateGraph: The compiled `StateGraph`.
*类型提示*: {'checkpointer': 'None | bool | langgraph.checkpoint.base.BaseCheckpointSaver', 'cache': 'langgraph.cache.base.BaseCache | None', 'store': 'langgraph.store.base.BaseStore | None', 'interrupt_before': "typing.Union[typing.Literal['*'], list[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], list[str], NoneType]", 'debug': "<class 'bool'>", 'name': 'str | None', 'return': 'langgraph.graph.state.CompiledStateGraph[~StateT, ~ContextT, ~InputT, ~OutputT]'}
##### `set_conditional_entry_point(self, path: 'Callable[..., Hashable | Sequence[Hashable]] | Callable[..., Awaitable[Hashable | Sequence[Hashable]]] | Runnable[Any, Hashable | Sequence[Hashable]]', path_map: 'dict[Hashable, str] | list[str] | None' = None) -> 'Self'`
  Sets a conditional entry point in the graph.
  
  Args:
      path: The callable that determines the next node or nodes.
  
          If not specifying `path_map` it should return one or more nodes.
  
          If it returns END, the graph will stop execution.
      path_map: Optional mapping of paths to node names.
  
          If omitted the paths returned by `path` should be node names.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
*类型提示*: {'path': 'typing.Union[collections.abc.Callable[..., collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]], collections.abc.Callable[..., collections.abc.Awaitable[collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]], langchain_core.runnables.base.Runnable[typing.Any, collections.abc.Hashable | collections.abc.Sequence[collections.abc.Hashable]]]', 'path_map': 'dict[collections.abc.Hashable, str] | list[str] | None', 'return': 'typing.Self'}
##### `set_entry_point(self, key: 'str') -> 'Self'`
  Specifies the first node to be called in the graph.
  
  Equivalent to calling `add_edge(START, key)`.
  
  Parameters:
      key (str): The key of the node to set as the entry point.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
*类型提示*: {'key': "<class 'str'>", 'return': 'typing.Self'}
##### `set_finish_point(self, key: 'str') -> 'Self'`
  Marks a node as a finish point of the graph.
  
  If the graph reaches this node, it will cease execution.
  
  Parameters:
      key (str): The key of the node to set as the finish point.
  
  Returns:
      Self: The instance of the graph, allowing for method chaining.
*类型提示*: {'key': "<class 'str'>", 'return': 'typing.Self'}
##### `validate(self, interrupt: 'Sequence[str] | None' = None) -> 'Self'`
*类型提示*: {'interrupt': 'collections.abc.Sequence[str] | None', 'return': 'typing.Self'}


## 函数
###### 函数: `add_messages`
**签名**: `add_messages(left: 'Messages | None' = None, right: 'Messages | None' = None, **kwargs: 'Any') -> 'Messages | Callable[[Messages, Messages], Messages]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/graph/message.py`

**描述**:
  Merges two lists of messages, updating existing messages by ID.
  
  By default, this ensures the state is "append-only", unless the
  new message has the same ID as an existing message.
  
  Args:
      left: The base list of `Messages`.
      right: The list of `Messages` (or single `Message`) to merge
          into the base list.
      format: The format to return messages in. If `None` then `Messages` will be
          returned as is. If `langchain-openai` then `Messages` will be returned as
          `BaseMessage` objects with their contents formatted to match OpenAI message
          format, meaning contents can be string, `'text'` blocks, or `'image_url'` blocks
          and tool responses are returned as their own `ToolMessage` objects.
  
          !!! important "Requirement"
  
              Must have `langchain-core>=0.3.11` installed to use this feature.
  
  Returns:
      A new list of messages with the messages from `right` merged into `left`.
      If a message in `right` has the same ID as a message in `left`, the
          message from `right` will replace the message from `left`.
  
  Example: Basic usage
      ```python
      from langchain_core.messages import AIMessage, HumanMessage
  
      msgs1 = [HumanMessage(content="Hello", id="1")]
      msgs2 = [AIMessage(content="Hi there!", id="2")]
      add_messages(msgs1, msgs2)
      # [HumanMessage(content='Hello', id='1'), AIMessage(content='Hi there!', id='2')]
      ```
  
  Example: Overwrite existing message
      ```python
      msgs1 = [HumanMessage(content="Hello", id="1")]
      msgs2 = [HumanMessage(content="Hello again", id="1")]
      add_messages(msgs1, msgs2)
      # [HumanMessage(content='Hello again', id='1')]
      ```
  
  Example: Use in a StateGraph
      ```python
      from typing import Annotated
      from typing_extensions import TypedDict
      from langgraph.graph import StateGraph
  
  
      class State(TypedDict):
          messages: Annotated[list, add_messages]
  
  
      builder = StateGraph(State)
      builder.add_node("chatbot", lambda state: {"messages": [("assistant", "Hello")]})
      builder.set_entry_point("chatbot")
      builder.set_finish_point("chatbot")
      graph = builder.compile()
      graph.invoke({})
      # {'messages': [AIMessage(content='Hello', id=...)]}
      ```
  
  Example: Use OpenAI message format
      ```python
      from typing import Annotated
      from typing_extensions import TypedDict
      from langgraph.graph import StateGraph, add_messages
  
  
      class State(TypedDict):
          messages: Annotated[list, add_messages(format="langchain-openai")]
  
  
      def chatbot_node(state: State) -> list:
          return {
              "messages": [
                  {
                      "role": "user",
                      "content": [
                          {
                              "type": "text",
                              "text": "Here's an image:",
                              "cache_control": {"type": "ephemeral"},
                          },
                          {
                              "type": "image",
                              "source": {
                                  "type": "base64",
                                  "media_type": "image/jpeg",
                                  "data": "1234",
                              },
                          },
                      ],
                  },
              ]
          }
  
  
      builder = StateGraph(State)
      builder.add_node("chatbot", chatbot_node)
      builder.set_entry_point("chatbot")
      builder.set_finish_point("chatbot")
      graph = builder.compile()
      graph.invoke({"messages": []})
      # {
      #     'messages': [
      #         HumanMessage(
      #             content=[
      #                 {"type": "text", "text": "Here's an image:"},
      #                 {
      #                     "type": "image_url",
      #                     "image_url": {"url": "data:image/jpeg;base64,1234"},
      #                 },
      #             ],
      #         ),
      #     ]
      # }
      ```

**类型提示**:
- `left`: list[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]] | langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any] | None
- `right`: list[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]] | langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any] | None
- `kwargs`: typing.Any
- `return`: list[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]] | langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any] | collections.abc.Callable[[list[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]] | langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any], list[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]] | langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]], list[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]] | langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]]

#### 模块: `langgraph.managed`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/managed/__init__.py`


## 子模块
###### 模块: `langgraph.managed.base`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/managed/base.py`


## 类
######## 类: `ManagedValue`(ABC, Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/managed/base.py`

**描述**:
  Helper class that provides a standard way to create an ABC using
  inheritance.

**方法**:
##### `get(scratchpad: langgraph._internal._scratchpad.PregelScratchpad) -> ~V`
*类型提示*: {'scratchpad': "<class 'langgraph._internal._scratchpad.PregelScratchpad'>", 'return': '~V'}


## 函数
######## 函数: `is_managed_value`
**签名**: `is_managed_value(value: Any) -> TypeGuard[type[langgraph.managed.base.ManagedValue]]`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/managed/base.py`

**类型提示**:
- `value`: typing.Any
- `return`: typing.TypeGuard[type[langgraph.managed.base.ManagedValue]]


## 常量
- `U` (TypeVar): ~U
- `V` (TypeVar): ~V
###### 模块: `langgraph.managed.is_last_step`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/managed/is_last_step.py`


## 类
######## 类: `IsLastStepManager`(ManagedValue)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/managed/is_last_step.py`

**描述**:
  Helper class that provides a standard way to create an ABC using
  inheritance.

**方法**:
##### `get(scratchpad: langgraph._internal._scratchpad.PregelScratchpad) -> bool`
*类型提示*: {'scratchpad': "<class 'langgraph._internal._scratchpad.PregelScratchpad'>", 'return': "<class 'bool'>"}

######## 类: `RemainingStepsManager`(ManagedValue)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/managed/is_last_step.py`

**描述**:
  Helper class that provides a standard way to create an ABC using
  inheritance.

**方法**:
##### `get(scratchpad: langgraph._internal._scratchpad.PregelScratchpad) -> int`
*类型提示*: {'scratchpad': "<class 'langgraph._internal._scratchpad.PregelScratchpad'>", 'return': "<class 'int'>"}

#### 模块: `langgraph.prebuilt`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/__init__.py`

**描述**:
langgraph.prebuilt exposes a higher-level API for creating and executing agents and tools.


## 子模块
###### 模块: `langgraph.prebuilt.chat_agent_executor`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/chat_agent_executor.py`


## 类
######## 类: `AgentState`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/chat_agent_executor.py`

**描述**:
The state of the agent.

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

######## 类: `AgentStatePydantic`(BaseModel)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/chat_agent_executor.py`

**描述**:
The state of the agent.

**属性**:
- `model_computed_fields`: dict
- `model_config`: dict
- `model_fields`: dict

**特性 (Properties)**:
- `model_extra` -   Get extra fields set during validation.
  
          Returns:
              A dictionary of extra fields, or `None` if `config.extra` is not set to `"allow"`.
- `model_fields_set` -   Returns the set of fields that have been explicitly set on this model instance.
  
          Returns:
              A set of strings representing the fields that have been set,
                  i.e. that were not filled from defaults.

**方法**:
##### `construct(_fields_set: 'set[str] | None' = None, **values: 'Any') -> 'Self'`
*类型提示*: {'_fields_set': 'set[str] | None', 'values': 'typing.Any', 'return': 'typing.Self'}
##### `copy(self, *, include: 'AbstractSetIntStr | MappingIntStrAny | None' = None, exclude: 'AbstractSetIntStr | MappingIntStrAny | None' = None, update: 'Dict[str, Any] | None' = None, deep: 'bool' = False) -> 'Self'`
  Returns a copy of the model.
  
  !!! warning "Deprecated"
      This method is now deprecated; use `model_copy` instead.
  
  If you need `include` or `exclude`, use:
  
  ```python {test="skip" lint="skip"}
  data = self.model_dump(include=include, exclude=exclude, round_trip=True)
  data = {**data, **(update or {})}
  copied = self.model_validate(data)
  ```
  
  Args:
      include: Optional set or mapping specifying which fields to include in the copied model.
      exclude: Optional set or mapping specifying which fields to exclude in the copied model.
      update: Optional dictionary of field-value pairs to override field values in the copied model.
      deep: If True, the values of fields that are Pydantic models will be deep-copied.
  
  Returns:
      A copy of the model with included, excluded and updated fields as specified.
##### `dict(self, *, include: 'IncEx | None' = None, exclude: 'IncEx | None' = None, by_alias: 'bool' = False, exclude_unset: 'bool' = False, exclude_defaults: 'bool' = False, exclude_none: 'bool' = False) -> 'Dict[str, Any]'`
*类型提示*: {'include': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'exclude': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'by_alias': "<class 'bool'>", 'exclude_unset': "<class 'bool'>", 'exclude_defaults': "<class 'bool'>", 'exclude_none': "<class 'bool'>", 'return': 'typing.Dict[str, typing.Any]'}
##### `from_orm(obj: 'Any') -> 'Self'`
*类型提示*: {'obj': 'typing.Any', 'return': 'typing.Self'}
##### `json(self, *, include: 'IncEx | None' = None, exclude: 'IncEx | None' = None, by_alias: 'bool' = False, exclude_unset: 'bool' = False, exclude_defaults: 'bool' = False, exclude_none: 'bool' = False, encoder: 'Callable[[Any], Any] | None' = PydanticUndefined, models_as_dict: 'bool' = PydanticUndefined, **dumps_kwargs: 'Any') -> 'str'`
*类型提示*: {'include': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'exclude': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'by_alias': "<class 'bool'>", 'exclude_unset': "<class 'bool'>", 'exclude_defaults': "<class 'bool'>", 'exclude_none': "<class 'bool'>", 'encoder': 'typing.Optional[typing.Callable[[typing.Any], typing.Any]]', 'models_as_dict': "<class 'bool'>", 'dumps_kwargs': 'typing.Any', 'return': "<class 'str'>"}
##### `model_construct(_fields_set: 'set[str] | None' = None, **values: 'Any') -> 'Self'`
  Creates a new instance of the `Model` class with validated data.
  
  Creates a new model setting `__dict__` and `__pydantic_fields_set__` from trusted or pre-validated data.
  Default values are respected, but no other validation is performed.
  
  !!! note
      `model_construct()` generally respects the `model_config.extra` setting on the provided model.
      That is, if `model_config.extra == 'allow'`, then all extra passed values are added to the model instance's `__dict__`
      and `__pydantic_extra__` fields. If `model_config.extra == 'ignore'` (the default), then all extra passed values are ignored.
      Because no validation is performed with a call to `model_construct()`, having `model_config.extra == 'forbid'` does not result in
      an error if extra values are passed, but they will be ignored.
  
  Args:
      _fields_set: A set of field names that were originally explicitly set during instantiation. If provided,
          this is directly used for the [`model_fields_set`][pydantic.BaseModel.model_fields_set] attribute.
          Otherwise, the field names from the `values` argument will be used.
      values: Trusted or pre-validated data dictionary.
  
  Returns:
      A new instance of the `Model` class with validated data.
*类型提示*: {'_fields_set': 'set[str] | None', 'values': 'typing.Any', 'return': 'typing.Self'}
##### `model_copy(self, *, update: 'Mapping[str, Any] | None' = None, deep: 'bool' = False) -> 'Self'`
  !!! abstract "Usage Documentation"
      [`model_copy`](../concepts/models.md#model-copy)
  
  Returns a copy of the model.
  
  !!! note
      The underlying instance's [`__dict__`][object.__dict__] attribute is copied. This
      might have unexpected side effects if you store anything in it, on top of the model
      fields (e.g. the value of [cached properties][functools.cached_property]).
  
  Args:
      update: Values to change/add in the new model. Note: the data is not validated
          before creating the new model. You should trust this data.
      deep: Set to `True` to make a deep copy of the model.
  
  Returns:
      New model instance.
*类型提示*: {'update': 'collections.abc.Mapping[str, typing.Any] | None', 'deep': "<class 'bool'>", 'return': 'typing.Self'}
##### `model_dump(self, *, mode: "Literal['json', 'python'] | str" = 'python', include: 'IncEx | None' = None, exclude: 'IncEx | None' = None, context: 'Any | None' = None, by_alias: 'bool | None' = None, exclude_unset: 'bool' = False, exclude_defaults: 'bool' = False, exclude_none: 'bool' = False, exclude_computed_fields: 'bool' = False, round_trip: 'bool' = False, warnings: "bool | Literal['none', 'warn', 'error']" = True, fallback: 'Callable[[Any], Any] | None' = None, serialize_as_any: 'bool' = False) -> 'dict[str, Any]'`
  !!! abstract "Usage Documentation"
      [`model_dump`](../concepts/serialization.md#python-mode)
  
  Generate a dictionary representation of the model, optionally specifying which fields to include or exclude.
  
  Args:
      mode: The mode in which `to_python` should run.
          If mode is 'json', the output will only contain JSON serializable types.
          If mode is 'python', the output may contain non-JSON-serializable Python objects.
      include: A set of fields to include in the output.
      exclude: A set of fields to exclude from the output.
      context: Additional context to pass to the serializer.
      by_alias: Whether to use the field's alias in the dictionary key if defined.
      exclude_unset: Whether to exclude fields that have not been explicitly set.
      exclude_defaults: Whether to exclude fields that are set to their default value.
      exclude_none: Whether to exclude fields that have a value of `None`.
      exclude_computed_fields: Whether to exclude computed fields.
          While this can be useful for round-tripping, it is usually recommended to use the dedicated
          `round_trip` parameter instead.
      round_trip: If True, dumped values should be valid as input for non-idempotent types such as Json[T].
      warnings: How to handle serialization errors. False/"none" ignores them, True/"warn" logs errors,
          "error" raises a [`PydanticSerializationError`][pydantic_core.PydanticSerializationError].
      fallback: A function to call when an unknown value is encountered. If not provided,
          a [`PydanticSerializationError`][pydantic_core.PydanticSerializationError] error is raised.
      serialize_as_any: Whether to serialize fields with duck-typing serialization behavior.
  
  Returns:
      A dictionary representation of the model.
*类型提示*: {'mode': "typing.Union[typing.Literal['json', 'python'], str]", 'include': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'exclude': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'context': 'typing.Any | None', 'by_alias': 'bool | None', 'exclude_unset': "<class 'bool'>", 'exclude_defaults': "<class 'bool'>", 'exclude_none': "<class 'bool'>", 'exclude_computed_fields': "<class 'bool'>", 'round_trip': "<class 'bool'>", 'warnings': "typing.Union[bool, typing.Literal['none', 'warn', 'error']]", 'fallback': 'typing.Optional[typing.Callable[[typing.Any], typing.Any]]', 'serialize_as_any': "<class 'bool'>", 'return': 'dict[str, typing.Any]'}
##### `model_dump_json(self, *, indent: 'int | None' = None, ensure_ascii: 'bool' = False, include: 'IncEx | None' = None, exclude: 'IncEx | None' = None, context: 'Any | None' = None, by_alias: 'bool | None' = None, exclude_unset: 'bool' = False, exclude_defaults: 'bool' = False, exclude_none: 'bool' = False, exclude_computed_fields: 'bool' = False, round_trip: 'bool' = False, warnings: "bool | Literal['none', 'warn', 'error']" = True, fallback: 'Callable[[Any], Any] | None' = None, serialize_as_any: 'bool' = False) -> 'str'`
  !!! abstract "Usage Documentation"
      [`model_dump_json`](../concepts/serialization.md#json-mode)
  
  Generates a JSON representation of the model using Pydantic's `to_json` method.
  
  Args:
      indent: Indentation to use in the JSON output. If None is passed, the output will be compact.
      ensure_ascii: If `True`, the output is guaranteed to have all incoming non-ASCII characters escaped.
          If `False` (the default), these characters will be output as-is.
      include: Field(s) to include in the JSON output.
      exclude: Field(s) to exclude from the JSON output.
      context: Additional context to pass to the serializer.
      by_alias: Whether to serialize using field aliases.
      exclude_unset: Whether to exclude fields that have not been explicitly set.
      exclude_defaults: Whether to exclude fields that are set to their default value.
      exclude_none: Whether to exclude fields that have a value of `None`.
      exclude_computed_fields: Whether to exclude computed fields.
          While this can be useful for round-tripping, it is usually recommended to use the dedicated
          `round_trip` parameter instead.
      round_trip: If True, dumped values should be valid as input for non-idempotent types such as Json[T].
      warnings: How to handle serialization errors. False/"none" ignores them, True/"warn" logs errors,
          "error" raises a [`PydanticSerializationError`][pydantic_core.PydanticSerializationError].
      fallback: A function to call when an unknown value is encountered. If not provided,
          a [`PydanticSerializationError`][pydantic_core.PydanticSerializationError] error is raised.
      serialize_as_any: Whether to serialize fields with duck-typing serialization behavior.
  
  Returns:
      A JSON string representation of the model.
*类型提示*: {'indent': 'int | None', 'ensure_ascii': "<class 'bool'>", 'include': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'exclude': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'context': 'typing.Any | None', 'by_alias': 'bool | None', 'exclude_unset': "<class 'bool'>", 'exclude_defaults': "<class 'bool'>", 'exclude_none': "<class 'bool'>", 'exclude_computed_fields': "<class 'bool'>", 'round_trip': "<class 'bool'>", 'warnings': "typing.Union[bool, typing.Literal['none', 'warn', 'error']]", 'fallback': 'typing.Optional[typing.Callable[[typing.Any], typing.Any]]', 'serialize_as_any': "<class 'bool'>", 'return': "<class 'str'>"}
##### `model_json_schema(by_alias: 'bool' = True, ref_template: 'str' = '#/$defs/{model}', schema_generator: 'type[GenerateJsonSchema]' = <class 'pydantic.json_schema.GenerateJsonSchema'>, mode: 'JsonSchemaMode' = 'validation', *, union_format: "Literal['any_of', 'primitive_type_array']" = 'any_of') -> 'dict[str, Any]'`
  Generates a JSON schema for a model class.
  
  Args:
      by_alias: Whether to use attribute aliases or not.
      ref_template: The reference template.
      union_format: The format to use when combining schemas from unions together. Can be one of:
  
          - `'any_of'`: Use the [`anyOf`](https://json-schema.org/understanding-json-schema/reference/combining#anyOf)
          keyword to combine schemas (the default).
          - `'primitive_type_array'`: Use the [`type`](https://json-schema.org/understanding-json-schema/reference/type)
          keyword as an array of strings, containing each type of the combination. If any of the schemas is not a primitive
          type (`string`, `boolean`, `null`, `integer` or `number`) or contains constraints/metadata, falls back to
          `any_of`.
      schema_generator: To override the logic used to generate the JSON schema, as a subclass of
          `GenerateJsonSchema` with your desired modifications
      mode: The mode in which to generate the schema.
  
  Returns:
      The JSON schema for the given model class.
*类型提示*: {'by_alias': "<class 'bool'>", 'ref_template': "<class 'str'>", 'schema_generator': 'type[pydantic.json_schema.GenerateJsonSchema]', 'mode': "typing.Literal['validation', 'serialization']", 'union_format': "typing.Literal['any_of', 'primitive_type_array']", 'return': 'dict[str, typing.Any]'}
##### `model_parametrized_name(params: 'tuple[type[Any], ...]') -> 'str'`
  Compute the class name for parametrizations of generic classes.
  
  This method can be overridden to achieve a custom naming scheme for generic BaseModels.
  
  Args:
      params: Tuple of types of the class. Given a generic class
          `Model` with 2 type variables and a concrete model `Model[str, int]`,
          the value `(str, int)` would be passed to `params`.
  
  Returns:
      String representing the new class where `params` are passed to `cls` as type variables.
  
  Raises:
      TypeError: Raised when trying to generate concrete names for non-generic models.
*类型提示*: {'params': 'tuple[type[typing.Any], ...]', 'return': "<class 'str'>"}
##### `model_post_init(self, context: 'Any', /) -> 'None'`
  Override this method to perform additional initialization after `__init__` and `model_construct`.
  This is useful if you want to do some validation that requires the entire model to be initialized.
*类型提示*: {'context': 'typing.Any', 'return': "<class 'NoneType'>"}
##### `model_rebuild(*, force: 'bool' = False, raise_errors: 'bool' = True, _parent_namespace_depth: 'int' = 2, _types_namespace: 'MappingNamespace | None' = None) -> 'bool | None'`
  Try to rebuild the pydantic-core schema for the model.
  
  This may be necessary when one of the annotations is a ForwardRef which could not be resolved during
  the initial attempt to build the schema, and automatic rebuilding fails.
  
  Args:
      force: Whether to force the rebuilding of the model schema, defaults to `False`.
      raise_errors: Whether to raise errors, defaults to `True`.
      _parent_namespace_depth: The depth level of the parent namespace, defaults to 2.
      _types_namespace: The types namespace, defaults to `None`.
  
  Returns:
      Returns `None` if the schema is already "complete" and rebuilding was not required.
      If rebuilding _was_ required, returns `True` if rebuilding was successful, otherwise `False`.
##### `model_validate(obj: 'Any', *, strict: 'bool | None' = None, extra: 'ExtraValues | None' = None, from_attributes: 'bool | None' = None, context: 'Any | None' = None, by_alias: 'bool | None' = None, by_name: 'bool | None' = None) -> 'Self'`
  Validate a pydantic model instance.
  
  Args:
      obj: The object to validate.
      strict: Whether to enforce types strictly.
      extra: Whether to ignore, allow, or forbid extra data during model validation.
          See the [`extra` configuration value][pydantic.ConfigDict.extra] for details.
      from_attributes: Whether to extract data from object attributes.
      context: Additional context to pass to the validator.
      by_alias: Whether to use the field's alias when validating against the provided input data.
      by_name: Whether to use the field's name when validating against the provided input data.
  
  Raises:
      ValidationError: If the object could not be validated.
  
  Returns:
      The validated model instance.
*类型提示*: {'obj': 'typing.Any', 'strict': 'bool | None', 'extra': "typing.Optional[typing.Literal['allow', 'ignore', 'forbid']]", 'from_attributes': 'bool | None', 'context': 'typing.Any | None', 'by_alias': 'bool | None', 'by_name': 'bool | None', 'return': 'typing.Self'}
##### `model_validate_json(json_data: 'str | bytes | bytearray', *, strict: 'bool | None' = None, extra: 'ExtraValues | None' = None, context: 'Any | None' = None, by_alias: 'bool | None' = None, by_name: 'bool | None' = None) -> 'Self'`
  !!! abstract "Usage Documentation"
      [JSON Parsing](../concepts/json.md#json-parsing)
  
  Validate the given JSON data against the Pydantic model.
  
  Args:
      json_data: The JSON data to validate.
      strict: Whether to enforce types strictly.
      extra: Whether to ignore, allow, or forbid extra data during model validation.
          See the [`extra` configuration value][pydantic.ConfigDict.extra] for details.
      context: Extra variables to pass to the validator.
      by_alias: Whether to use the field's alias when validating against the provided input data.
      by_name: Whether to use the field's name when validating against the provided input data.
  
  Returns:
      The validated Pydantic model.
  
  Raises:
      ValidationError: If `json_data` is not a JSON string or the object could not be validated.
*类型提示*: {'json_data': 'str | bytes | bytearray', 'strict': 'bool | None', 'extra': "typing.Optional[typing.Literal['allow', 'ignore', 'forbid']]", 'context': 'typing.Any | None', 'by_alias': 'bool | None', 'by_name': 'bool | None', 'return': 'typing.Self'}
##### `model_validate_strings(obj: 'Any', *, strict: 'bool | None' = None, extra: 'ExtraValues | None' = None, context: 'Any | None' = None, by_alias: 'bool | None' = None, by_name: 'bool | None' = None) -> 'Self'`
  Validate the given object with string data against the Pydantic model.
  
  Args:
      obj: The object containing string data to validate.
      strict: Whether to enforce types strictly.
      extra: Whether to ignore, allow, or forbid extra data during model validation.
          See the [`extra` configuration value][pydantic.ConfigDict.extra] for details.
      context: Extra variables to pass to the validator.
      by_alias: Whether to use the field's alias when validating against the provided input data.
      by_name: Whether to use the field's name when validating against the provided input data.
  
  Returns:
      The validated Pydantic model.
*类型提示*: {'obj': 'typing.Any', 'strict': 'bool | None', 'extra': "typing.Optional[typing.Literal['allow', 'ignore', 'forbid']]", 'context': 'typing.Any | None', 'by_alias': 'bool | None', 'by_name': 'bool | None', 'return': 'typing.Self'}
##### `parse_file(path: 'str | Path', *, content_type: 'str | None' = None, encoding: 'str' = 'utf8', proto: 'DeprecatedParseProtocol | None' = None, allow_pickle: 'bool' = False) -> 'Self'`
##### `parse_obj(obj: 'Any') -> 'Self'`
*类型提示*: {'obj': 'typing.Any', 'return': 'typing.Self'}
##### `parse_raw(b: 'str | bytes', *, content_type: 'str | None' = None, encoding: 'str' = 'utf8', proto: 'DeprecatedParseProtocol | None' = None, allow_pickle: 'bool' = False) -> 'Self'`
##### `schema(by_alias: 'bool' = True, ref_template: 'str' = '#/$defs/{model}') -> 'Dict[str, Any]'`
*类型提示*: {'by_alias': "<class 'bool'>", 'ref_template': "<class 'str'>", 'return': 'typing.Dict[str, typing.Any]'}
##### `schema_json(*, by_alias: 'bool' = True, ref_template: 'str' = '#/$defs/{model}', **dumps_kwargs: 'Any') -> 'str'`
*类型提示*: {'by_alias': "<class 'bool'>", 'ref_template': "<class 'str'>", 'dumps_kwargs': 'typing.Any', 'return': "<class 'str'>"}
##### `update_forward_refs(**localns: 'Any') -> 'None'`
*类型提示*: {'localns': 'typing.Any', 'return': "<class 'NoneType'>"}
##### `validate(value: 'Any') -> 'Self'`
*类型提示*: {'value': 'typing.Any', 'return': 'typing.Self'}

######## 类: `AgentStateWithStructuredResponse`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/chat_agent_executor.py`

**描述**:
The state of the agent with a structured response.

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

######## 类: `AgentStateWithStructuredResponsePydantic`(AgentStatePydantic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/chat_agent_executor.py`

**描述**:
The state of the agent with a structured response.

**属性**:
- `model_computed_fields`: dict
- `model_config`: dict
- `model_fields`: dict

**特性 (Properties)**:
- `model_extra` -   Get extra fields set during validation.
  
          Returns:
              A dictionary of extra fields, or `None` if `config.extra` is not set to `"allow"`.
- `model_fields_set` -   Returns the set of fields that have been explicitly set on this model instance.
  
          Returns:
              A set of strings representing the fields that have been set,
                  i.e. that were not filled from defaults.

**方法**:
##### `construct(_fields_set: 'set[str] | None' = None, **values: 'Any') -> 'Self'`
*类型提示*: {'_fields_set': 'set[str] | None', 'values': 'typing.Any', 'return': 'typing.Self'}
##### `copy(self, *, include: 'AbstractSetIntStr | MappingIntStrAny | None' = None, exclude: 'AbstractSetIntStr | MappingIntStrAny | None' = None, update: 'Dict[str, Any] | None' = None, deep: 'bool' = False) -> 'Self'`
  Returns a copy of the model.
  
  !!! warning "Deprecated"
      This method is now deprecated; use `model_copy` instead.
  
  If you need `include` or `exclude`, use:
  
  ```python {test="skip" lint="skip"}
  data = self.model_dump(include=include, exclude=exclude, round_trip=True)
  data = {**data, **(update or {})}
  copied = self.model_validate(data)
  ```
  
  Args:
      include: Optional set or mapping specifying which fields to include in the copied model.
      exclude: Optional set or mapping specifying which fields to exclude in the copied model.
      update: Optional dictionary of field-value pairs to override field values in the copied model.
      deep: If True, the values of fields that are Pydantic models will be deep-copied.
  
  Returns:
      A copy of the model with included, excluded and updated fields as specified.
##### `dict(self, *, include: 'IncEx | None' = None, exclude: 'IncEx | None' = None, by_alias: 'bool' = False, exclude_unset: 'bool' = False, exclude_defaults: 'bool' = False, exclude_none: 'bool' = False) -> 'Dict[str, Any]'`
*类型提示*: {'include': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'exclude': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'by_alias': "<class 'bool'>", 'exclude_unset': "<class 'bool'>", 'exclude_defaults': "<class 'bool'>", 'exclude_none': "<class 'bool'>", 'return': 'typing.Dict[str, typing.Any]'}
##### `from_orm(obj: 'Any') -> 'Self'`
*类型提示*: {'obj': 'typing.Any', 'return': 'typing.Self'}
##### `json(self, *, include: 'IncEx | None' = None, exclude: 'IncEx | None' = None, by_alias: 'bool' = False, exclude_unset: 'bool' = False, exclude_defaults: 'bool' = False, exclude_none: 'bool' = False, encoder: 'Callable[[Any], Any] | None' = PydanticUndefined, models_as_dict: 'bool' = PydanticUndefined, **dumps_kwargs: 'Any') -> 'str'`
*类型提示*: {'include': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'exclude': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'by_alias': "<class 'bool'>", 'exclude_unset': "<class 'bool'>", 'exclude_defaults': "<class 'bool'>", 'exclude_none': "<class 'bool'>", 'encoder': 'typing.Optional[typing.Callable[[typing.Any], typing.Any]]', 'models_as_dict': "<class 'bool'>", 'dumps_kwargs': 'typing.Any', 'return': "<class 'str'>"}
##### `model_construct(_fields_set: 'set[str] | None' = None, **values: 'Any') -> 'Self'`
  Creates a new instance of the `Model` class with validated data.
  
  Creates a new model setting `__dict__` and `__pydantic_fields_set__` from trusted or pre-validated data.
  Default values are respected, but no other validation is performed.
  
  !!! note
      `model_construct()` generally respects the `model_config.extra` setting on the provided model.
      That is, if `model_config.extra == 'allow'`, then all extra passed values are added to the model instance's `__dict__`
      and `__pydantic_extra__` fields. If `model_config.extra == 'ignore'` (the default), then all extra passed values are ignored.
      Because no validation is performed with a call to `model_construct()`, having `model_config.extra == 'forbid'` does not result in
      an error if extra values are passed, but they will be ignored.
  
  Args:
      _fields_set: A set of field names that were originally explicitly set during instantiation. If provided,
          this is directly used for the [`model_fields_set`][pydantic.BaseModel.model_fields_set] attribute.
          Otherwise, the field names from the `values` argument will be used.
      values: Trusted or pre-validated data dictionary.
  
  Returns:
      A new instance of the `Model` class with validated data.
*类型提示*: {'_fields_set': 'set[str] | None', 'values': 'typing.Any', 'return': 'typing.Self'}
##### `model_copy(self, *, update: 'Mapping[str, Any] | None' = None, deep: 'bool' = False) -> 'Self'`
  !!! abstract "Usage Documentation"
      [`model_copy`](../concepts/models.md#model-copy)
  
  Returns a copy of the model.
  
  !!! note
      The underlying instance's [`__dict__`][object.__dict__] attribute is copied. This
      might have unexpected side effects if you store anything in it, on top of the model
      fields (e.g. the value of [cached properties][functools.cached_property]).
  
  Args:
      update: Values to change/add in the new model. Note: the data is not validated
          before creating the new model. You should trust this data.
      deep: Set to `True` to make a deep copy of the model.
  
  Returns:
      New model instance.
*类型提示*: {'update': 'collections.abc.Mapping[str, typing.Any] | None', 'deep': "<class 'bool'>", 'return': 'typing.Self'}
##### `model_dump(self, *, mode: "Literal['json', 'python'] | str" = 'python', include: 'IncEx | None' = None, exclude: 'IncEx | None' = None, context: 'Any | None' = None, by_alias: 'bool | None' = None, exclude_unset: 'bool' = False, exclude_defaults: 'bool' = False, exclude_none: 'bool' = False, exclude_computed_fields: 'bool' = False, round_trip: 'bool' = False, warnings: "bool | Literal['none', 'warn', 'error']" = True, fallback: 'Callable[[Any], Any] | None' = None, serialize_as_any: 'bool' = False) -> 'dict[str, Any]'`
  !!! abstract "Usage Documentation"
      [`model_dump`](../concepts/serialization.md#python-mode)
  
  Generate a dictionary representation of the model, optionally specifying which fields to include or exclude.
  
  Args:
      mode: The mode in which `to_python` should run.
          If mode is 'json', the output will only contain JSON serializable types.
          If mode is 'python', the output may contain non-JSON-serializable Python objects.
      include: A set of fields to include in the output.
      exclude: A set of fields to exclude from the output.
      context: Additional context to pass to the serializer.
      by_alias: Whether to use the field's alias in the dictionary key if defined.
      exclude_unset: Whether to exclude fields that have not been explicitly set.
      exclude_defaults: Whether to exclude fields that are set to their default value.
      exclude_none: Whether to exclude fields that have a value of `None`.
      exclude_computed_fields: Whether to exclude computed fields.
          While this can be useful for round-tripping, it is usually recommended to use the dedicated
          `round_trip` parameter instead.
      round_trip: If True, dumped values should be valid as input for non-idempotent types such as Json[T].
      warnings: How to handle serialization errors. False/"none" ignores them, True/"warn" logs errors,
          "error" raises a [`PydanticSerializationError`][pydantic_core.PydanticSerializationError].
      fallback: A function to call when an unknown value is encountered. If not provided,
          a [`PydanticSerializationError`][pydantic_core.PydanticSerializationError] error is raised.
      serialize_as_any: Whether to serialize fields with duck-typing serialization behavior.
  
  Returns:
      A dictionary representation of the model.
*类型提示*: {'mode': "typing.Union[typing.Literal['json', 'python'], str]", 'include': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'exclude': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'context': 'typing.Any | None', 'by_alias': 'bool | None', 'exclude_unset': "<class 'bool'>", 'exclude_defaults': "<class 'bool'>", 'exclude_none': "<class 'bool'>", 'exclude_computed_fields': "<class 'bool'>", 'round_trip': "<class 'bool'>", 'warnings': "typing.Union[bool, typing.Literal['none', 'warn', 'error']]", 'fallback': 'typing.Optional[typing.Callable[[typing.Any], typing.Any]]', 'serialize_as_any': "<class 'bool'>", 'return': 'dict[str, typing.Any]'}
##### `model_dump_json(self, *, indent: 'int | None' = None, ensure_ascii: 'bool' = False, include: 'IncEx | None' = None, exclude: 'IncEx | None' = None, context: 'Any | None' = None, by_alias: 'bool | None' = None, exclude_unset: 'bool' = False, exclude_defaults: 'bool' = False, exclude_none: 'bool' = False, exclude_computed_fields: 'bool' = False, round_trip: 'bool' = False, warnings: "bool | Literal['none', 'warn', 'error']" = True, fallback: 'Callable[[Any], Any] | None' = None, serialize_as_any: 'bool' = False) -> 'str'`
  !!! abstract "Usage Documentation"
      [`model_dump_json`](../concepts/serialization.md#json-mode)
  
  Generates a JSON representation of the model using Pydantic's `to_json` method.
  
  Args:
      indent: Indentation to use in the JSON output. If None is passed, the output will be compact.
      ensure_ascii: If `True`, the output is guaranteed to have all incoming non-ASCII characters escaped.
          If `False` (the default), these characters will be output as-is.
      include: Field(s) to include in the JSON output.
      exclude: Field(s) to exclude from the JSON output.
      context: Additional context to pass to the serializer.
      by_alias: Whether to serialize using field aliases.
      exclude_unset: Whether to exclude fields that have not been explicitly set.
      exclude_defaults: Whether to exclude fields that are set to their default value.
      exclude_none: Whether to exclude fields that have a value of `None`.
      exclude_computed_fields: Whether to exclude computed fields.
          While this can be useful for round-tripping, it is usually recommended to use the dedicated
          `round_trip` parameter instead.
      round_trip: If True, dumped values should be valid as input for non-idempotent types such as Json[T].
      warnings: How to handle serialization errors. False/"none" ignores them, True/"warn" logs errors,
          "error" raises a [`PydanticSerializationError`][pydantic_core.PydanticSerializationError].
      fallback: A function to call when an unknown value is encountered. If not provided,
          a [`PydanticSerializationError`][pydantic_core.PydanticSerializationError] error is raised.
      serialize_as_any: Whether to serialize fields with duck-typing serialization behavior.
  
  Returns:
      A JSON string representation of the model.
*类型提示*: {'indent': 'int | None', 'ensure_ascii': "<class 'bool'>", 'include': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'exclude': "typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], collections.abc.Mapping[str, typing.Union[set[int], set[str], collections.abc.Mapping[int, typing.Union[ForwardRef('IncEx'), bool]], collections.abc.Mapping[str, typing.Union[ForwardRef('IncEx'), bool]], bool]], NoneType]", 'context': 'typing.Any | None', 'by_alias': 'bool | None', 'exclude_unset': "<class 'bool'>", 'exclude_defaults': "<class 'bool'>", 'exclude_none': "<class 'bool'>", 'exclude_computed_fields': "<class 'bool'>", 'round_trip': "<class 'bool'>", 'warnings': "typing.Union[bool, typing.Literal['none', 'warn', 'error']]", 'fallback': 'typing.Optional[typing.Callable[[typing.Any], typing.Any]]', 'serialize_as_any': "<class 'bool'>", 'return': "<class 'str'>"}
##### `model_json_schema(by_alias: 'bool' = True, ref_template: 'str' = '#/$defs/{model}', schema_generator: 'type[GenerateJsonSchema]' = <class 'pydantic.json_schema.GenerateJsonSchema'>, mode: 'JsonSchemaMode' = 'validation', *, union_format: "Literal['any_of', 'primitive_type_array']" = 'any_of') -> 'dict[str, Any]'`
  Generates a JSON schema for a model class.
  
  Args:
      by_alias: Whether to use attribute aliases or not.
      ref_template: The reference template.
      union_format: The format to use when combining schemas from unions together. Can be one of:
  
          - `'any_of'`: Use the [`anyOf`](https://json-schema.org/understanding-json-schema/reference/combining#anyOf)
          keyword to combine schemas (the default).
          - `'primitive_type_array'`: Use the [`type`](https://json-schema.org/understanding-json-schema/reference/type)
          keyword as an array of strings, containing each type of the combination. If any of the schemas is not a primitive
          type (`string`, `boolean`, `null`, `integer` or `number`) or contains constraints/metadata, falls back to
          `any_of`.
      schema_generator: To override the logic used to generate the JSON schema, as a subclass of
          `GenerateJsonSchema` with your desired modifications
      mode: The mode in which to generate the schema.
  
  Returns:
      The JSON schema for the given model class.
*类型提示*: {'by_alias': "<class 'bool'>", 'ref_template': "<class 'str'>", 'schema_generator': 'type[pydantic.json_schema.GenerateJsonSchema]', 'mode': "typing.Literal['validation', 'serialization']", 'union_format': "typing.Literal['any_of', 'primitive_type_array']", 'return': 'dict[str, typing.Any]'}
##### `model_parametrized_name(params: 'tuple[type[Any], ...]') -> 'str'`
  Compute the class name for parametrizations of generic classes.
  
  This method can be overridden to achieve a custom naming scheme for generic BaseModels.
  
  Args:
      params: Tuple of types of the class. Given a generic class
          `Model` with 2 type variables and a concrete model `Model[str, int]`,
          the value `(str, int)` would be passed to `params`.
  
  Returns:
      String representing the new class where `params` are passed to `cls` as type variables.
  
  Raises:
      TypeError: Raised when trying to generate concrete names for non-generic models.
*类型提示*: {'params': 'tuple[type[typing.Any], ...]', 'return': "<class 'str'>"}
##### `model_post_init(self, context: 'Any', /) -> 'None'`
  Override this method to perform additional initialization after `__init__` and `model_construct`.
  This is useful if you want to do some validation that requires the entire model to be initialized.
*类型提示*: {'context': 'typing.Any', 'return': "<class 'NoneType'>"}
##### `model_rebuild(*, force: 'bool' = False, raise_errors: 'bool' = True, _parent_namespace_depth: 'int' = 2, _types_namespace: 'MappingNamespace | None' = None) -> 'bool | None'`
  Try to rebuild the pydantic-core schema for the model.
  
  This may be necessary when one of the annotations is a ForwardRef which could not be resolved during
  the initial attempt to build the schema, and automatic rebuilding fails.
  
  Args:
      force: Whether to force the rebuilding of the model schema, defaults to `False`.
      raise_errors: Whether to raise errors, defaults to `True`.
      _parent_namespace_depth: The depth level of the parent namespace, defaults to 2.
      _types_namespace: The types namespace, defaults to `None`.
  
  Returns:
      Returns `None` if the schema is already "complete" and rebuilding was not required.
      If rebuilding _was_ required, returns `True` if rebuilding was successful, otherwise `False`.
##### `model_validate(obj: 'Any', *, strict: 'bool | None' = None, extra: 'ExtraValues | None' = None, from_attributes: 'bool | None' = None, context: 'Any | None' = None, by_alias: 'bool | None' = None, by_name: 'bool | None' = None) -> 'Self'`
  Validate a pydantic model instance.
  
  Args:
      obj: The object to validate.
      strict: Whether to enforce types strictly.
      extra: Whether to ignore, allow, or forbid extra data during model validation.
          See the [`extra` configuration value][pydantic.ConfigDict.extra] for details.
      from_attributes: Whether to extract data from object attributes.
      context: Additional context to pass to the validator.
      by_alias: Whether to use the field's alias when validating against the provided input data.
      by_name: Whether to use the field's name when validating against the provided input data.
  
  Raises:
      ValidationError: If the object could not be validated.
  
  Returns:
      The validated model instance.
*类型提示*: {'obj': 'typing.Any', 'strict': 'bool | None', 'extra': "typing.Optional[typing.Literal['allow', 'ignore', 'forbid']]", 'from_attributes': 'bool | None', 'context': 'typing.Any | None', 'by_alias': 'bool | None', 'by_name': 'bool | None', 'return': 'typing.Self'}
##### `model_validate_json(json_data: 'str | bytes | bytearray', *, strict: 'bool | None' = None, extra: 'ExtraValues | None' = None, context: 'Any | None' = None, by_alias: 'bool | None' = None, by_name: 'bool | None' = None) -> 'Self'`
  !!! abstract "Usage Documentation"
      [JSON Parsing](../concepts/json.md#json-parsing)
  
  Validate the given JSON data against the Pydantic model.
  
  Args:
      json_data: The JSON data to validate.
      strict: Whether to enforce types strictly.
      extra: Whether to ignore, allow, or forbid extra data during model validation.
          See the [`extra` configuration value][pydantic.ConfigDict.extra] for details.
      context: Extra variables to pass to the validator.
      by_alias: Whether to use the field's alias when validating against the provided input data.
      by_name: Whether to use the field's name when validating against the provided input data.
  
  Returns:
      The validated Pydantic model.
  
  Raises:
      ValidationError: If `json_data` is not a JSON string or the object could not be validated.
*类型提示*: {'json_data': 'str | bytes | bytearray', 'strict': 'bool | None', 'extra': "typing.Optional[typing.Literal['allow', 'ignore', 'forbid']]", 'context': 'typing.Any | None', 'by_alias': 'bool | None', 'by_name': 'bool | None', 'return': 'typing.Self'}
##### `model_validate_strings(obj: 'Any', *, strict: 'bool | None' = None, extra: 'ExtraValues | None' = None, context: 'Any | None' = None, by_alias: 'bool | None' = None, by_name: 'bool | None' = None) -> 'Self'`
  Validate the given object with string data against the Pydantic model.
  
  Args:
      obj: The object containing string data to validate.
      strict: Whether to enforce types strictly.
      extra: Whether to ignore, allow, or forbid extra data during model validation.
          See the [`extra` configuration value][pydantic.ConfigDict.extra] for details.
      context: Extra variables to pass to the validator.
      by_alias: Whether to use the field's alias when validating against the provided input data.
      by_name: Whether to use the field's name when validating against the provided input data.
  
  Returns:
      The validated Pydantic model.
*类型提示*: {'obj': 'typing.Any', 'strict': 'bool | None', 'extra': "typing.Optional[typing.Literal['allow', 'ignore', 'forbid']]", 'context': 'typing.Any | None', 'by_alias': 'bool | None', 'by_name': 'bool | None', 'return': 'typing.Self'}
##### `parse_file(path: 'str | Path', *, content_type: 'str | None' = None, encoding: 'str' = 'utf8', proto: 'DeprecatedParseProtocol | None' = None, allow_pickle: 'bool' = False) -> 'Self'`
##### `parse_obj(obj: 'Any') -> 'Self'`
*类型提示*: {'obj': 'typing.Any', 'return': 'typing.Self'}
##### `parse_raw(b: 'str | bytes', *, content_type: 'str | None' = None, encoding: 'str' = 'utf8', proto: 'DeprecatedParseProtocol | None' = None, allow_pickle: 'bool' = False) -> 'Self'`
##### `schema(by_alias: 'bool' = True, ref_template: 'str' = '#/$defs/{model}') -> 'Dict[str, Any]'`
*类型提示*: {'by_alias': "<class 'bool'>", 'ref_template': "<class 'str'>", 'return': 'typing.Dict[str, typing.Any]'}
##### `schema_json(*, by_alias: 'bool' = True, ref_template: 'str' = '#/$defs/{model}', **dumps_kwargs: 'Any') -> 'str'`
*类型提示*: {'by_alias': "<class 'bool'>", 'ref_template': "<class 'str'>", 'dumps_kwargs': 'typing.Any', 'return': "<class 'str'>"}
##### `update_forward_refs(**localns: 'Any') -> 'None'`
*类型提示*: {'localns': 'typing.Any', 'return': "<class 'NoneType'>"}
##### `validate(value: 'Any') -> 'Self'`
*类型提示*: {'value': 'typing.Any', 'return': 'typing.Self'}


## 函数
######## 函数: `create_react_agent`
**签名**: `create_react_agent(model: Union[str, langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]], langchain_core.messages.base.BaseMessage | str], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], langchain_core.language_models.chat_models.BaseChatModel], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], collections.abc.Awaitable[langchain_core.language_models.chat_models.BaseChatModel]], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]], langchain_core.messages.base.BaseMessage]], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], collections.abc.Awaitable[langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]], langchain_core.messages.base.BaseMessage]]]], tools: collections.abc.Sequence[langchain_core.tools.base.BaseTool | collections.abc.Callable | dict[str, typing.Any]] | langgraph.prebuilt.tool_node.ToolNode, *, prompt: Union[langchain_core.messages.system.SystemMessage, str, collections.abc.Callable[[~StateSchema], langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]]], langchain_core.runnables.base.Runnable[~StateSchema, langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]]], NoneType] = None, response_format: dict | type[pydantic.main.BaseModel] | tuple[str, dict | type[pydantic.main.BaseModel]] | None = None, pre_model_hook: Union[langchain_core.runnables.base.Runnable[-Input, +Output], collections.abc.Callable[[-Input], +Output], collections.abc.Callable[[-Input], collections.abc.Awaitable[+Output]], collections.abc.Callable[[collections.abc.Iterator[-Input]], collections.abc.Iterator[+Output]], collections.abc.Callable[[collections.abc.AsyncIterator[-Input]], collections.abc.AsyncIterator[+Output]], langchain_core.runnables.base._RunnableCallableSync[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsync[-Input, +Output], langchain_core.runnables.base._RunnableCallableIterator[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsyncIterator[-Input, +Output], collections.abc.Mapping[str, Any], langgraph._internal._runnable._RunnableWithWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithStore[-Input, +Output], langgraph._internal._runnable._RunnableWithWriterStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriterStore[-Input, +Output], NoneType] = None, post_model_hook: Union[langchain_core.runnables.base.Runnable[-Input, +Output], collections.abc.Callable[[-Input], +Output], collections.abc.Callable[[-Input], collections.abc.Awaitable[+Output]], collections.abc.Callable[[collections.abc.Iterator[-Input]], collections.abc.Iterator[+Output]], collections.abc.Callable[[collections.abc.AsyncIterator[-Input]], collections.abc.AsyncIterator[+Output]], langchain_core.runnables.base._RunnableCallableSync[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsync[-Input, +Output], langchain_core.runnables.base._RunnableCallableIterator[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsyncIterator[-Input, +Output], collections.abc.Mapping[str, Any], langgraph._internal._runnable._RunnableWithWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithStore[-Input, +Output], langgraph._internal._runnable._RunnableWithWriterStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriterStore[-Input, +Output], NoneType] = None, state_schema: type[~StateSchema] | None = None, context_schema: type[typing.Any] | None = None, checkpointer: None | bool | langgraph.checkpoint.base.BaseCheckpointSaver = None, store: langgraph.store.base.BaseStore | None = None, interrupt_before: list[str] | None = None, interrupt_after: list[str] | None = None, debug: bool = False, version: Literal['v1', 'v2'] = 'v2', name: str | None = None, **deprecated_kwargs: Any) -> langgraph.graph.state.CompiledStateGraph`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/typing_extensions.py`

**描述**:
  Creates an agent graph that calls tools in a loop until a stopping condition is met.
  
  For more details on using `create_react_agent`, visit [Agents](https://langchain-ai.github.io/langgraph/agents/overview/) documentation.
  
  Args:
      model: The language model for the agent. Supports static and dynamic
          model selection.
  
          - **Static model**: A chat model instance (e.g.,
              [`ChatOpenAI`][langchain_openai.ChatOpenAI]) or string identifier (e.g.,
              `"openai:gpt-4"`)
          - **Dynamic model**: A callable with signature
              `(state, runtime) -> BaseChatModel` that returns different models
              based on runtime context
  
              If the model has tools bound via `bind_tools` or other configurations,
              the return type should be a `Runnable[LanguageModelInput, BaseMessage]`
              Coroutines are also supported, allowing for asynchronous model selection.
  
          Dynamic functions receive graph state and runtime, enabling
          context-dependent model selection. Must return a `BaseChatModel`
          instance. For tool calling, bind tools using `.bind_tools()`.
          Bound tools must be a subset of the `tools` parameter.
  
          !!! example "Dynamic model"
  
              ```python
              from dataclasses import dataclass
  
              @dataclass
              class ModelContext:
                  model_name: str = "gpt-3.5-turbo"
  
              # Instantiate models globally
              gpt4_model = ChatOpenAI(model="gpt-4")
              gpt35_model = ChatOpenAI(model="gpt-3.5-turbo")
  
              def select_model(state: AgentState, runtime: Runtime[ModelContext]) -> ChatOpenAI:
                  model_name = runtime.context.model_name
                  model = gpt4_model if model_name == "gpt-4" else gpt35_model
                  return model.bind_tools(tools)
              ```
  
          !!! note "Dynamic Model Requirements"
  
              Ensure returned models have appropriate tools bound via
              `.bind_tools()` and support required functionality. Bound tools
              must be a subset of those specified in the `tools` parameter.
  
      tools: A list of tools or a `ToolNode` instance.
          If an empty list is provided, the agent will consist of a single LLM node without tool calling.
      prompt: An optional prompt for the LLM. Can take a few different forms:
  
          - `str`: This is converted to a `SystemMessage` and added to the beginning of the list of messages in `state["messages"]`.
          - `SystemMessage`: this is added to the beginning of the list of messages in `state["messages"]`.
          - `Callable`: This function should take in full graph state and the output is then passed to the language model.
          - `Runnable`: This runnable should take in full graph state and the output is then passed to the language model.
  
      response_format: An optional schema for the final agent output.
  
          If provided, output will be formatted to match the given schema and returned in the 'structured_response' state key.
  
          If not provided, `structured_response` will not be present in the output state.
  
          Can be passed in as:
  
          - An OpenAI function/tool schema,
          - A JSON Schema,
          - A TypedDict class,
          - A Pydantic class.
          - A tuple `(prompt, schema)`, where schema is one of the above.
              The prompt will be used together with the model that is being used to
              generate the structured response.
  
          !!! Important
              `response_format` requires the model to support `.with_structured_output`
  
          !!! Note
              The graph will make a separate call to the LLM to generate the structured response after the agent loop is finished.
              This is not the only strategy to get structured responses, see more options in [this guide](https://langchain-ai.github.io/langgraph/how-tos/react-agent-structured-output/).
  
      pre_model_hook: An optional node to add before the `agent` node (i.e., the node that calls the LLM).
          Useful for managing long message histories (e.g., message trimming, summarization, etc.).
          Pre-model hook must be a callable or a runnable that takes in current graph state and returns a state update in the form of
              ```python
              # At least one of `messages` or `llm_input_messages` MUST be provided
              {
                  # If provided, will UPDATE the `messages` in the state
                  "messages": [RemoveMessage(id=REMOVE_ALL_MESSAGES), ...],
                  # If provided, will be used as the input to the LLM,
                  # and will NOT UPDATE `messages` in the state
                  "llm_input_messages": [...],
                  # Any other state keys that need to be propagated
                  ...
              }
              ```
  
          !!! Important
              At least one of `messages` or `llm_input_messages` MUST be provided and will be used as an input to the `agent` node.
              The rest of the keys will be added to the graph state.
  
          !!! Warning
              If you are returning `messages` in the pre-model hook, you should OVERWRITE the `messages` key by doing the following:
  
              ```python
              {
                  "messages": [RemoveMessage(id=REMOVE_ALL_MESSAGES), *new_messages]
                  ...
              }
              ```
      post_model_hook: An optional node to add after the `agent` node (i.e., the node that calls the LLM).
          Useful for implementing human-in-the-loop, guardrails, validation, or other post-processing.
          Post-model hook must be a callable or a runnable that takes in current graph state and returns a state update.
  
          !!! Note
              Only available with `version="v2"`.
      state_schema: An optional state schema that defines graph state.
          Must have `messages` and `remaining_steps` keys.
          Defaults to `AgentState` that defines those two keys.
          !!! Note
              `remaining_steps` is used to limit the number of steps the react agent can take.
              Calculated roughly as `recursion_limit` - `total_steps_taken`.
              If `remaining_steps` is less than 2 and tool calls are present in the response,
              the react agent will return a final AI Message with
              the content "Sorry, need more steps to process this request.".
              No `GraphRecusionError` will be raised in this case.
  
      context_schema: An optional schema for runtime context.
      checkpointer: An optional checkpoint saver object. This is used for persisting
          the state of the graph (e.g., as chat memory) for a single thread (e.g., a single conversation).
      store: An optional store object. This is used for persisting data
          across multiple threads (e.g., multiple conversations / users).
      interrupt_before: An optional list of node names to interrupt before.
          Should be one of the following: `"agent"`, `"tools"`.
  
          This is useful if you want to add a user confirmation or other interrupt before taking an action.
      interrupt_after: An optional list of node names to interrupt after.
          Should be one of the following: `"agent"`, `"tools"`.
  
          This is useful if you want to return directly or run additional processing on an output.
      debug: A flag indicating whether to enable debug mode.
      version: Determines the version of the graph to create.
  
          Can be one of:
  
          - `"v1"`: The tool node processes a single message. All tool
              calls in the message are executed in parallel within the tool node.
          - `"v2"`: The tool node processes a tool call.
              Tool calls are distributed across multiple instances of the tool
              node using the [Send](https://langchain-ai.github.io/langgraph/concepts/low_level/#send)
              API.
      name: An optional name for the `CompiledStateGraph`.
          This name will be automatically used when adding ReAct agent graph to another graph as a subgraph node -
          particularly useful for building multi-agent systems.
  
  !!! warning "`config_schema` Deprecated"
      The `config_schema` parameter is deprecated in v0.6.0 and support will be removed in v2.0.0.
      Please use `context_schema` instead to specify the schema for run-scoped context.
  
  
  Returns:
      A compiled LangChain `Runnable` that can be used for chat interactions.
  
  The "agent" node calls the language model with the messages list (after applying the prompt).
  If the resulting AIMessage contains `tool_calls`, the graph will then call the ["tools"][langgraph.prebuilt.tool_node.ToolNode].
  The "tools" node executes the tools (1 tool per `tool_call`) and adds the responses to the messages list
  as `ToolMessage` objects. The agent node then calls the language model again.
  The process repeats until no more `tool_calls` are present in the response.
  The agent then returns the full list of messages as a dictionary containing the key `'messages'`.
  
  ``` mermaid
      sequenceDiagram
          participant U as User
          participant A as LLM
          participant T as Tools
          U->>A: Initial input
          Note over A: Prompt + LLM
          loop while tool_calls present
              A->>T: Execute tools
              T-->>A: ToolMessage for each tool_calls
          end
          A->>U: Return final state
  ```
  
  Example:
      ```python
      from langgraph.prebuilt import create_react_agent
  
      def check_weather(location: str) -> str:
          '''Return the weather forecast for the specified location.'''
          return f"It's always sunny in {location}"
  
      graph = create_react_agent(
          "anthropic:claude-3-7-sonnet-latest",
          tools=[check_weather],
          prompt="You are a helpful assistant",
      )
      inputs = {"messages": [{"role": "user", "content": "what is the weather in sf"}]}
      for chunk in graph.stream(inputs, stream_mode="updates"):
          print(chunk)
      ```

**类型提示**:
- `model`: typing.Union[str, langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]], langchain_core.messages.base.BaseMessage | str], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], langchain_core.language_models.chat_models.BaseChatModel], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], collections.abc.Awaitable[langchain_core.language_models.chat_models.BaseChatModel]], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]], langchain_core.messages.base.BaseMessage]], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], collections.abc.Awaitable[langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]], langchain_core.messages.base.BaseMessage]]]]
- `tools`: collections.abc.Sequence[langchain_core.tools.base.BaseTool | collections.abc.Callable | dict[str, typing.Any]] | langgraph.prebuilt.tool_node.ToolNode
- `prompt`: typing.Union[langchain_core.messages.system.SystemMessage, str, collections.abc.Callable[[~StateSchema], langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]]], langchain_core.runnables.base.Runnable[~StateSchema, langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]]], NoneType]
- `response_format`: dict | type[pydantic.main.BaseModel] | tuple[str, dict | type[pydantic.main.BaseModel]] | None
- `pre_model_hook`: typing.Union[langchain_core.runnables.base.Runnable[-Input, +Output], collections.abc.Callable[[-Input], +Output], collections.abc.Callable[[-Input], collections.abc.Awaitable[+Output]], collections.abc.Callable[[collections.abc.Iterator[-Input]], collections.abc.Iterator[+Output]], collections.abc.Callable[[collections.abc.AsyncIterator[-Input]], collections.abc.AsyncIterator[+Output]], langchain_core.runnables.base._RunnableCallableSync[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsync[-Input, +Output], langchain_core.runnables.base._RunnableCallableIterator[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsyncIterator[-Input, +Output], collections.abc.Mapping[str, typing.Any], langgraph._internal._runnable._RunnableWithWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithStore[-Input, +Output], langgraph._internal._runnable._RunnableWithWriterStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriterStore[-Input, +Output], NoneType]
- `post_model_hook`: typing.Union[langchain_core.runnables.base.Runnable[-Input, +Output], collections.abc.Callable[[-Input], +Output], collections.abc.Callable[[-Input], collections.abc.Awaitable[+Output]], collections.abc.Callable[[collections.abc.Iterator[-Input]], collections.abc.Iterator[+Output]], collections.abc.Callable[[collections.abc.AsyncIterator[-Input]], collections.abc.AsyncIterator[+Output]], langchain_core.runnables.base._RunnableCallableSync[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsync[-Input, +Output], langchain_core.runnables.base._RunnableCallableIterator[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsyncIterator[-Input, +Output], collections.abc.Mapping[str, typing.Any], langgraph._internal._runnable._RunnableWithWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithStore[-Input, +Output], langgraph._internal._runnable._RunnableWithWriterStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriterStore[-Input, +Output], NoneType]
- `state_schema`: type[~StateSchema] | None
- `context_schema`: type[typing.Any] | None
- `checkpointer`: None | bool | langgraph.checkpoint.base.BaseCheckpointSaver
- `store`: langgraph.store.base.BaseStore | None
- `interrupt_before`: list[str] | None
- `interrupt_after`: list[str] | None
- `debug`: <class 'bool'>
- `version`: typing.Literal['v1', 'v2']
- `name`: str | None
- `deprecated_kwargs`: typing.Any
- `return`: <class 'langgraph.graph.state.CompiledStateGraph'>

######## 函数: `create_tool_calling_executor`
**签名**: `create_tool_calling_executor(model: Union[str, langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]], langchain_core.messages.base.BaseMessage | str], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], langchain_core.language_models.chat_models.BaseChatModel], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], collections.abc.Awaitable[langchain_core.language_models.chat_models.BaseChatModel]], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]], langchain_core.messages.base.BaseMessage]], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], collections.abc.Awaitable[langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]], langchain_core.messages.base.BaseMessage]]]], tools: collections.abc.Sequence[langchain_core.tools.base.BaseTool | collections.abc.Callable | dict[str, typing.Any]] | langgraph.prebuilt.tool_node.ToolNode, *, prompt: Union[langchain_core.messages.system.SystemMessage, str, collections.abc.Callable[[~StateSchema], langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]]], langchain_core.runnables.base.Runnable[~StateSchema, langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]]], NoneType] = None, response_format: dict | type[pydantic.main.BaseModel] | tuple[str, dict | type[pydantic.main.BaseModel]] | None = None, pre_model_hook: Union[langchain_core.runnables.base.Runnable[-Input, +Output], collections.abc.Callable[[-Input], +Output], collections.abc.Callable[[-Input], collections.abc.Awaitable[+Output]], collections.abc.Callable[[collections.abc.Iterator[-Input]], collections.abc.Iterator[+Output]], collections.abc.Callable[[collections.abc.AsyncIterator[-Input]], collections.abc.AsyncIterator[+Output]], langchain_core.runnables.base._RunnableCallableSync[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsync[-Input, +Output], langchain_core.runnables.base._RunnableCallableIterator[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsyncIterator[-Input, +Output], collections.abc.Mapping[str, Any], langgraph._internal._runnable._RunnableWithWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithStore[-Input, +Output], langgraph._internal._runnable._RunnableWithWriterStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriterStore[-Input, +Output], NoneType] = None, post_model_hook: Union[langchain_core.runnables.base.Runnable[-Input, +Output], collections.abc.Callable[[-Input], +Output], collections.abc.Callable[[-Input], collections.abc.Awaitable[+Output]], collections.abc.Callable[[collections.abc.Iterator[-Input]], collections.abc.Iterator[+Output]], collections.abc.Callable[[collections.abc.AsyncIterator[-Input]], collections.abc.AsyncIterator[+Output]], langchain_core.runnables.base._RunnableCallableSync[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsync[-Input, +Output], langchain_core.runnables.base._RunnableCallableIterator[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsyncIterator[-Input, +Output], collections.abc.Mapping[str, Any], langgraph._internal._runnable._RunnableWithWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithStore[-Input, +Output], langgraph._internal._runnable._RunnableWithWriterStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriterStore[-Input, +Output], NoneType] = None, state_schema: type[~StateSchema] | None = None, context_schema: type[typing.Any] | None = None, checkpointer: None | bool | langgraph.checkpoint.base.BaseCheckpointSaver = None, store: langgraph.store.base.BaseStore | None = None, interrupt_before: list[str] | None = None, interrupt_after: list[str] | None = None, debug: bool = False, version: Literal['v1', 'v2'] = 'v2', name: str | None = None, **deprecated_kwargs: Any) -> langgraph.graph.state.CompiledStateGraph`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/typing_extensions.py`

**描述**:
  Creates an agent graph that calls tools in a loop until a stopping condition is met.
  
  For more details on using `create_react_agent`, visit [Agents](https://langchain-ai.github.io/langgraph/agents/overview/) documentation.
  
  Args:
      model: The language model for the agent. Supports static and dynamic
          model selection.
  
          - **Static model**: A chat model instance (e.g.,
              [`ChatOpenAI`][langchain_openai.ChatOpenAI]) or string identifier (e.g.,
              `"openai:gpt-4"`)
          - **Dynamic model**: A callable with signature
              `(state, runtime) -> BaseChatModel` that returns different models
              based on runtime context
  
              If the model has tools bound via `bind_tools` or other configurations,
              the return type should be a `Runnable[LanguageModelInput, BaseMessage]`
              Coroutines are also supported, allowing for asynchronous model selection.
  
          Dynamic functions receive graph state and runtime, enabling
          context-dependent model selection. Must return a `BaseChatModel`
          instance. For tool calling, bind tools using `.bind_tools()`.
          Bound tools must be a subset of the `tools` parameter.
  
          !!! example "Dynamic model"
  
              ```python
              from dataclasses import dataclass
  
              @dataclass
              class ModelContext:
                  model_name: str = "gpt-3.5-turbo"
  
              # Instantiate models globally
              gpt4_model = ChatOpenAI(model="gpt-4")
              gpt35_model = ChatOpenAI(model="gpt-3.5-turbo")
  
              def select_model(state: AgentState, runtime: Runtime[ModelContext]) -> ChatOpenAI:
                  model_name = runtime.context.model_name
                  model = gpt4_model if model_name == "gpt-4" else gpt35_model
                  return model.bind_tools(tools)
              ```
  
          !!! note "Dynamic Model Requirements"
  
              Ensure returned models have appropriate tools bound via
              `.bind_tools()` and support required functionality. Bound tools
              must be a subset of those specified in the `tools` parameter.
  
      tools: A list of tools or a `ToolNode` instance.
          If an empty list is provided, the agent will consist of a single LLM node without tool calling.
      prompt: An optional prompt for the LLM. Can take a few different forms:
  
          - `str`: This is converted to a `SystemMessage` and added to the beginning of the list of messages in `state["messages"]`.
          - `SystemMessage`: this is added to the beginning of the list of messages in `state["messages"]`.
          - `Callable`: This function should take in full graph state and the output is then passed to the language model.
          - `Runnable`: This runnable should take in full graph state and the output is then passed to the language model.
  
      response_format: An optional schema for the final agent output.
  
          If provided, output will be formatted to match the given schema and returned in the 'structured_response' state key.
  
          If not provided, `structured_response` will not be present in the output state.
  
          Can be passed in as:
  
          - An OpenAI function/tool schema,
          - A JSON Schema,
          - A TypedDict class,
          - A Pydantic class.
          - A tuple `(prompt, schema)`, where schema is one of the above.
              The prompt will be used together with the model that is being used to
              generate the structured response.
  
          !!! Important
              `response_format` requires the model to support `.with_structured_output`
  
          !!! Note
              The graph will make a separate call to the LLM to generate the structured response after the agent loop is finished.
              This is not the only strategy to get structured responses, see more options in [this guide](https://langchain-ai.github.io/langgraph/how-tos/react-agent-structured-output/).
  
      pre_model_hook: An optional node to add before the `agent` node (i.e., the node that calls the LLM).
          Useful for managing long message histories (e.g., message trimming, summarization, etc.).
          Pre-model hook must be a callable or a runnable that takes in current graph state and returns a state update in the form of
              ```python
              # At least one of `messages` or `llm_input_messages` MUST be provided
              {
                  # If provided, will UPDATE the `messages` in the state
                  "messages": [RemoveMessage(id=REMOVE_ALL_MESSAGES), ...],
                  # If provided, will be used as the input to the LLM,
                  # and will NOT UPDATE `messages` in the state
                  "llm_input_messages": [...],
                  # Any other state keys that need to be propagated
                  ...
              }
              ```
  
          !!! Important
              At least one of `messages` or `llm_input_messages` MUST be provided and will be used as an input to the `agent` node.
              The rest of the keys will be added to the graph state.
  
          !!! Warning
              If you are returning `messages` in the pre-model hook, you should OVERWRITE the `messages` key by doing the following:
  
              ```python
              {
                  "messages": [RemoveMessage(id=REMOVE_ALL_MESSAGES), *new_messages]
                  ...
              }
              ```
      post_model_hook: An optional node to add after the `agent` node (i.e., the node that calls the LLM).
          Useful for implementing human-in-the-loop, guardrails, validation, or other post-processing.
          Post-model hook must be a callable or a runnable that takes in current graph state and returns a state update.
  
          !!! Note
              Only available with `version="v2"`.
      state_schema: An optional state schema that defines graph state.
          Must have `messages` and `remaining_steps` keys.
          Defaults to `AgentState` that defines those two keys.
          !!! Note
              `remaining_steps` is used to limit the number of steps the react agent can take.
              Calculated roughly as `recursion_limit` - `total_steps_taken`.
              If `remaining_steps` is less than 2 and tool calls are present in the response,
              the react agent will return a final AI Message with
              the content "Sorry, need more steps to process this request.".
              No `GraphRecusionError` will be raised in this case.
  
      context_schema: An optional schema for runtime context.
      checkpointer: An optional checkpoint saver object. This is used for persisting
          the state of the graph (e.g., as chat memory) for a single thread (e.g., a single conversation).
      store: An optional store object. This is used for persisting data
          across multiple threads (e.g., multiple conversations / users).
      interrupt_before: An optional list of node names to interrupt before.
          Should be one of the following: `"agent"`, `"tools"`.
  
          This is useful if you want to add a user confirmation or other interrupt before taking an action.
      interrupt_after: An optional list of node names to interrupt after.
          Should be one of the following: `"agent"`, `"tools"`.
  
          This is useful if you want to return directly or run additional processing on an output.
      debug: A flag indicating whether to enable debug mode.
      version: Determines the version of the graph to create.
  
          Can be one of:
  
          - `"v1"`: The tool node processes a single message. All tool
              calls in the message are executed in parallel within the tool node.
          - `"v2"`: The tool node processes a tool call.
              Tool calls are distributed across multiple instances of the tool
              node using the [Send](https://langchain-ai.github.io/langgraph/concepts/low_level/#send)
              API.
      name: An optional name for the `CompiledStateGraph`.
          This name will be automatically used when adding ReAct agent graph to another graph as a subgraph node -
          particularly useful for building multi-agent systems.
  
  !!! warning "`config_schema` Deprecated"
      The `config_schema` parameter is deprecated in v0.6.0 and support will be removed in v2.0.0.
      Please use `context_schema` instead to specify the schema for run-scoped context.
  
  
  Returns:
      A compiled LangChain `Runnable` that can be used for chat interactions.
  
  The "agent" node calls the language model with the messages list (after applying the prompt).
  If the resulting AIMessage contains `tool_calls`, the graph will then call the ["tools"][langgraph.prebuilt.tool_node.ToolNode].
  The "tools" node executes the tools (1 tool per `tool_call`) and adds the responses to the messages list
  as `ToolMessage` objects. The agent node then calls the language model again.
  The process repeats until no more `tool_calls` are present in the response.
  The agent then returns the full list of messages as a dictionary containing the key `'messages'`.
  
  ``` mermaid
      sequenceDiagram
          participant U as User
          participant A as LLM
          participant T as Tools
          U->>A: Initial input
          Note over A: Prompt + LLM
          loop while tool_calls present
              A->>T: Execute tools
              T-->>A: ToolMessage for each tool_calls
          end
          A->>U: Return final state
  ```
  
  Example:
      ```python
      from langgraph.prebuilt import create_react_agent
  
      def check_weather(location: str) -> str:
          '''Return the weather forecast for the specified location.'''
          return f"It's always sunny in {location}"
  
      graph = create_react_agent(
          "anthropic:claude-3-7-sonnet-latest",
          tools=[check_weather],
          prompt="You are a helpful assistant",
      )
      inputs = {"messages": [{"role": "user", "content": "what is the weather in sf"}]}
      for chunk in graph.stream(inputs, stream_mode="updates"):
          print(chunk)
      ```

**类型提示**:
- `model`: typing.Union[str, langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]], langchain_core.messages.base.BaseMessage | str], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], langchain_core.language_models.chat_models.BaseChatModel], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], collections.abc.Awaitable[langchain_core.language_models.chat_models.BaseChatModel]], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]], langchain_core.messages.base.BaseMessage]], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], collections.abc.Awaitable[langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]], langchain_core.messages.base.BaseMessage]]]]
- `tools`: collections.abc.Sequence[langchain_core.tools.base.BaseTool | collections.abc.Callable | dict[str, typing.Any]] | langgraph.prebuilt.tool_node.ToolNode
- `prompt`: typing.Union[langchain_core.messages.system.SystemMessage, str, collections.abc.Callable[[~StateSchema], langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]]], langchain_core.runnables.base.Runnable[~StateSchema, langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]]], NoneType]
- `response_format`: dict | type[pydantic.main.BaseModel] | tuple[str, dict | type[pydantic.main.BaseModel]] | None
- `pre_model_hook`: typing.Union[langchain_core.runnables.base.Runnable[-Input, +Output], collections.abc.Callable[[-Input], +Output], collections.abc.Callable[[-Input], collections.abc.Awaitable[+Output]], collections.abc.Callable[[collections.abc.Iterator[-Input]], collections.abc.Iterator[+Output]], collections.abc.Callable[[collections.abc.AsyncIterator[-Input]], collections.abc.AsyncIterator[+Output]], langchain_core.runnables.base._RunnableCallableSync[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsync[-Input, +Output], langchain_core.runnables.base._RunnableCallableIterator[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsyncIterator[-Input, +Output], collections.abc.Mapping[str, typing.Any], langgraph._internal._runnable._RunnableWithWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithStore[-Input, +Output], langgraph._internal._runnable._RunnableWithWriterStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriterStore[-Input, +Output], NoneType]
- `post_model_hook`: typing.Union[langchain_core.runnables.base.Runnable[-Input, +Output], collections.abc.Callable[[-Input], +Output], collections.abc.Callable[[-Input], collections.abc.Awaitable[+Output]], collections.abc.Callable[[collections.abc.Iterator[-Input]], collections.abc.Iterator[+Output]], collections.abc.Callable[[collections.abc.AsyncIterator[-Input]], collections.abc.AsyncIterator[+Output]], langchain_core.runnables.base._RunnableCallableSync[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsync[-Input, +Output], langchain_core.runnables.base._RunnableCallableIterator[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsyncIterator[-Input, +Output], collections.abc.Mapping[str, typing.Any], langgraph._internal._runnable._RunnableWithWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithStore[-Input, +Output], langgraph._internal._runnable._RunnableWithWriterStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriterStore[-Input, +Output], NoneType]
- `state_schema`: type[~StateSchema] | None
- `context_schema`: type[typing.Any] | None
- `checkpointer`: None | bool | langgraph.checkpoint.base.BaseCheckpointSaver
- `store`: langgraph.store.base.BaseStore | None
- `interrupt_before`: list[str] | None
- `interrupt_after`: list[str] | None
- `debug`: <class 'bool'>
- `version`: typing.Literal['v1', 'v2']
- `name`: str | None
- `deprecated_kwargs`: typing.Any
- `return`: <class 'langgraph.graph.state.CompiledStateGraph'>


## 常量
- `StateSchema` (TypeVar): ~StateSchema
###### 模块: `langgraph.prebuilt.tool_node`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  Tool execution node for LangGraph workflows.
  
  This module provides prebuilt functionality for executing tools in LangGraph.
  
  Tools are functions that models can call to interact with external systems,
  APIs, databases, or perform computations.
  
  The module implements design patterns for:
  
  - Parallel execution of multiple tool calls for efficiency
  - Robust error handling with customizable error messages
  - State injection for tools that need access to graph state
  - Store injection for tools that need persistent storage
  - Command-based state updates for advanced control flow
  
  Key Components:
  
  - [`ToolNode`][langgraph.prebuilt.ToolNode]: Main class for executing tools in LangGraph workflows
  - [`InjectedState`][langgraph.prebuilt.InjectedState]: Annotation for injecting graph state into tools
  - [`InjectedStore`][langgraph.prebuilt.InjectedStore]: Annotation for injecting persistent store into tools
  - [`ToolRuntime`][langgraph.prebuilt.ToolRuntime]: Runtime information for tools, bundling together `state`, `context`,
      `config`, `stream_writer`, `tool_call_id`, and `store`
  - [`tools_condition`][langgraph.prebuilt.tools_condition]: Utility function for conditional routing based on tool calls
  
  Typical Usage:
      ```python
      from langchain_core.tools import tool
      from langchain.tools import ToolNode
  
  
      @tool
      def my_tool(x: int) -> str:
          return f"Result: {x}"
  
  
      tool_node = ToolNode([my_tool])
      ```


## 类
######## 类: `InjectedState`(InjectedToolArg)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  Annotation for injecting graph state into tool arguments.
  
  This annotation enables tools to access graph state without exposing state
  management details to the language model. Tools annotated with `InjectedState`
  receive state data automatically during execution while remaining invisible
  to the model's tool-calling interface.
  
  Args:
      field: Optional key to extract from the state dictionary. If `None`, the entire
          state is injected. If specified, only that field's value is injected.
          This allows tools to request specific state components rather than
          processing the full state structure.
  
  Example:
      ```python
      from typing import List
      from typing_extensions import Annotated, TypedDict
  
      from langchain_core.messages import BaseMessage, AIMessage
      from langchain.tools import InjectedState, ToolNode, tool
  
  
      class AgentState(TypedDict):
          messages: List[BaseMessage]
          foo: str
  
  
      @tool
      def state_tool(x: int, state: Annotated[dict, InjectedState]) -> str:
          '''Do something with state.'''
          if len(state["messages"]) > 2:
              return state["foo"] + str(x)
          else:
              return "not enough messages"
  
  
      @tool
      def foo_tool(x: int, foo: Annotated[str, InjectedState("foo")]) -> str:
          '''Do something else with state.'''
          return foo + str(x + 1)
  
  
      node = ToolNode([state_tool, foo_tool])
  
      tool_call1 = {"name": "state_tool", "args": {"x": 1}, "id": "1", "type": "tool_call"}
      tool_call2 = {"name": "foo_tool", "args": {"x": 1}, "id": "2", "type": "tool_call"}
      state = {
          "messages": [AIMessage("", tool_calls=[tool_call1, tool_call2])],
          "foo": "bar",
      }
      node.invoke(state)
      ```
  
      ```python
      [
          ToolMessage(content="not enough messages", name="state_tool", tool_call_id="1"),
          ToolMessage(content="bar2", name="foo_tool", tool_call_id="2"),
      ]
      ```
  
  !!! note
      - `InjectedState` arguments are automatically excluded from tool schemas
          presented to language models
      - `ToolNode` handles the injection process during execution
      - Tools can mix regular arguments (controlled by the model) with injected
          arguments (controlled by the system)
      - State injection occurs after the model generates tool calls but before
          tool execution

######## 类: `InjectedStore`(InjectedToolArg)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  Annotation for injecting persistent store into tool arguments.
  
  This annotation enables tools to access LangGraph's persistent storage system
  without exposing storage details to the language model. Tools annotated with
  `InjectedStore` receive the store instance automatically during execution while
  remaining invisible to the model's tool-calling interface.
  
  The store provides persistent, cross-session data storage that tools can use
  for maintaining context, user preferences, or any other data that needs to
  persist beyond individual workflow executions.
  
  !!! warning
      `InjectedStore` annotation requires `langchain-core >= 0.3.8`
  
  Example:
      ```python
      from typing_extensions import Annotated
      from langgraph.store.memory import InMemoryStore
      from langchain.tools import InjectedStore, ToolNode, tool
  
      @tool
      def save_preference(
          key: str,
          value: str,
          store: Annotated[Any, InjectedStore()]
      ) -> str:
          """Save user preference to persistent storage."""
          store.put(("preferences",), key, value)
          return f"Saved {key} = {value}"
  
      @tool
      def get_preference(
          key: str,
          store: Annotated[Any, InjectedStore()]
      ) -> str:
          """Retrieve user preference from persistent storage."""
          result = store.get(("preferences",), key)
          return result.value if result else "Not found"
      ```
  
      Usage with `ToolNode` and graph compilation:
  
      ```python
      from langgraph.graph import StateGraph
      from langgraph.store.memory import InMemoryStore
  
      store = InMemoryStore()
      tool_node = ToolNode([save_preference, get_preference])
  
      graph = StateGraph(State)
      graph.add_node("tools", tool_node)
      compiled_graph = graph.compile(store=store)  # Store is injected automatically
      ```
  
      Cross-session persistence:
  
      ```python
      # First session
      result1 = graph.invoke({"messages": [HumanMessage("Save my favorite color as blue")]})
  
      # Later session - data persists
      result2 = graph.invoke({"messages": [HumanMessage("What's my favorite color?")]})
      ```
  
  !!! note
      - `InjectedStore` arguments are automatically excluded from tool schemas
          presented to language models
      - The store instance is automatically injected by `ToolNode` during execution
      - Tools can access namespaced storage using the store's get/put methods
      - Store injection requires the graph to be compiled with a store instance
      - Multiple tools can share the same store instance for data consistency

######## 类: `ToolCallRequest`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  Tool execution request passed to tool call interceptors.
  
  Attributes:
      tool_call: Tool call dict with name, args, and id from model output.
      tool: BaseTool instance to be invoked, or None if tool is not
          registered with the `ToolNode`. When tool is `None`, interceptors can
          handle the request without validation. If the interceptor calls `execute()`,
          validation will occur and raise an error for unregistered tools.
      state: Agent state (`dict`, `list`, or `BaseModel`).
      runtime: LangGraph runtime context (optional, `None` if outside graph).

**方法**:
##### `override(self, **overrides: 'Unpack[_ToolCallRequestOverrides]') -> 'ToolCallRequest'`
  Replace the request with a new request with the given overrides.
  
  Returns a new `ToolCallRequest` instance with the specified attributes replaced.
  This follows an immutable pattern, leaving the original request unchanged.
  
  Args:
      **overrides: Keyword arguments for attributes to override.
  
          Supported keys:
  
          - tool_call: Tool call dict with `name`, `args`, and `id`
          - state: Agent state (`dict`, `list`, or `BaseModel`)
  
  Returns:
      New ToolCallRequest instance with specified overrides applied.
  
  Examples:
      ```python
      # Modify tool call arguments without mutating original
      modified_call = {**request.tool_call, "args": {"value": 10}}
      new_request = request.override(tool_call=modified_call)
  
      # Override multiple attributes
      new_request = request.override(tool_call=modified_call, state=new_state)
      ```
*类型提示*: {'overrides': 'typing.Unpack[langgraph.prebuilt.tool_node._ToolCallRequestOverrides]', 'return': "<class 'langgraph.prebuilt.tool_node.ToolCallRequest'>"}

######## 类: `ToolCallWithContext`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  ToolCall with additional context for graph state.
  
  This is an internal data structure meant to help the `ToolNode` accept
  tool calls with additional context (e.g. state) when dispatched using the
  Send API.
  
  The Send API is used in create_agent to distribute tool calls in parallel
  and support human-in-the-loop workflows where graph execution may be paused
  for an indefinite time.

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

######## 类: `ToolInvocationError`(ToolException)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  An error occurred while invoking a tool due to invalid arguments.
  
  This exception is only raised when invoking a tool using the `ToolNode`!

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

######## 类: `ToolNode`(RunnableCallable)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  A node for executing tools in LangGraph workflows.
  
  Handles tool execution patterns including function calls, state injection,
  persistent storage, and control flow. Manages parallel execution,
  error handling.
  
  Use `ToolNode` when building custom workflows that require fine-grained control over
  tool execution—for example, custom routing logic, specialized error handling, or
  non-standard agent architectures.
  
  For standard ReAct-style agents, use [`create_agent`][langchain.agents.create_agent]
  instead. It uses `ToolNode` internally with sensible defaults for the agent loop,
  conditional routing, and error handling.
  
  Input Formats:
      1. **Graph state** with `messages` key that has a list of messages:
          - Common representation for agentic workflows
          - Supports custom messages key via `messages_key` parameter
  
      2. **Message List**: `[AIMessage(..., tool_calls=[...])]`
          - List of messages with tool calls in the last AIMessage
  
      3. **Direct Tool Calls**: `[{"name": "tool", "args": {...}, "id": "1", "type": "tool_call"}]`
          - Bypasses message parsing for direct tool execution
          - For programmatic tool invocation and testing
  
  Output Formats:
      Output format depends on input type and tool behavior:
  
      **For Regular tools**:
  
      - Dict input → `{"messages": [ToolMessage(...)]}`
      - List input → `[ToolMessage(...)]`
  
      **For Command tools**:
  
      - Returns `[Command(...)]` or mixed list with regular tool outputs
      - `Command` can update state, trigger navigation, or send messages
  
  Args:
      tools: A sequence of tools that can be invoked by this node.
  
          Supports:
  
          - **BaseTool instances**: Tools with schemas and metadata
          - **Plain functions**: Automatically converted to tools with inferred schemas
  
      name: The name identifier for this node in the graph. Used for debugging
          and visualization.
      tags: Optional metadata tags to associate with the node for filtering
          and organization.
      handle_tool_errors: Configuration for error handling during tool execution.
          Supports multiple strategies:
  
          - `True`: Catch all errors and return a `ToolMessage` with the default
              error template containing the exception details.
          - `str`: Catch all errors and return a `ToolMessage` with this custom
              error message string.
          - `type[Exception]`: Only catch exceptions with the specified type and
              return the default error message for it.
          - `tuple[type[Exception], ...]`: Only catch exceptions with the specified
              types and return default error messages for them.
          - `Callable[..., str]`: Catch exceptions matching the callable's signature
              and return the string result of calling it with the exception.
          - `False`: Disable error handling entirely, allowing exceptions to
              propagate.
  
          Defaults to a callable that:
  
          - Catches tool invocation errors (due to invalid arguments provided by the
              model) and returns a descriptive error message
          - Ignores tool execution errors (they will be re-raised)
  
      messages_key: The key in the state dictionary that contains the message list.
          This same key will be used for the output `ToolMessage` objects.
  
          Allows custom state schemas with different message field names.
  
  Examples:
      Basic usage:
  
      ```python
      from langchain.tools import ToolNode
      from langchain_core.tools import tool
  
      @tool
      def calculator(a: int, b: int) -> int:
          """Add two numbers."""
          return a + b
  
      tool_node = ToolNode([calculator])
      ```
  
      State injection:
  
      ```python
      from typing_extensions import Annotated
      from langchain.tools import InjectedState
  
      @tool
      def context_tool(query: str, state: Annotated[dict, InjectedState]) -> str:
          """Some tool that uses state."""
          return f"Query: {query}, Messages: {len(state['messages'])}"
  
      tool_node = ToolNode([context_tool])
      ```
  
      Error handling:
  
      ```python
      def handle_errors(e: ValueError) -> str:
          return "Invalid input provided"
  
  
      tool_node = ToolNode([my_tool], handle_tool_errors=handle_errors)
      ```

**属性**:
- `name`: str

**特性 (Properties)**:
- `InputType` -   Input type.
  
          The type of input this `Runnable` accepts specified as a type annotation.
  
          Raises:
              TypeError: If the input type cannot be inferred.
- `OutputType` -   Output Type.
  
          The type of output this `Runnable` produces specified as a type annotation.
  
          Raises:
              TypeError: If the output type cannot be inferred.
- `config_specs` - List configurable fields for this `Runnable`.
- `input_schema` - The type of input this `Runnable` accepts specified as a Pydantic model.
- `output_schema` -   Output schema.
  
          The type of output this `Runnable` produces specified as a Pydantic model.
- `tools_by_name` - Mapping from tool name to BaseTool instance.

**方法**:
##### `abatch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs `ainvoke` in parallel using `asyncio.gather`.
  
  The default implementation of `batch` works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `abatch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'AsyncIterator[tuple[int, Output | Exception]]'`
  Run `ainvoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A tuple of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `ainvoke(self, input: 'Any', config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Any'`
  Transform a single input into an output.
  
  Args:
      input: The input to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
  
  Returns:
      The output of the `Runnable`.
*类型提示*: {'input': 'typing.Any', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'typing.Any'}
##### `as_tool(self, args_schema: 'type[BaseModel] | None' = None, *, name: 'str | None' = None, description: 'str | None' = None, arg_types: 'dict[str, type] | None' = None) -> 'BaseTool'`
  .. beta::
     This API is in beta and may change in the future.
  
  Create a `BaseTool` from a `Runnable`.
  
  `as_tool` will instantiate a `BaseTool` with a name, description, and
  `args_schema` from a `Runnable`. Where possible, schemas are inferred
  from `runnable.get_input_schema`.
  
  Alternatively (e.g., if the `Runnable` takes a dict as input and the specific
  `dict` keys are not typed), the schema can be specified directly with
  `args_schema`.
  
  You can also pass `arg_types` to just specify the required arguments and their
  types.
  
  Args:
      args_schema: The schema for the tool.
      name: The name of the tool.
      description: The description of the tool.
      arg_types: A dictionary of argument names to types.
  
  Returns:
      A `BaseTool` instance.
  
  !!! example "`TypedDict` input"
  
      ```python
      from typing_extensions import TypedDict
      from langchain_core.runnables import RunnableLambda
  
  
      class Args(TypedDict):
          a: int
          b: list[int]
  
  
      def f(x: Args) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool()
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `args_schema`"
  
      ```python
      from typing import Any
      from pydantic import BaseModel, Field
      from langchain_core.runnables import RunnableLambda
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
      class FSchema(BaseModel):
          """Apply a function to an integer and list of integers."""
  
          a: int = Field(..., description="Integer")
          b: list[int] = Field(..., description="List of ints")
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(FSchema)
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `arg_types`"
  
      ```python
      from typing import Any
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(arg_types={"a": int, "b": list[int]})
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`str` input"
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: str) -> str:
          return x + "a"
  
  
      def g(x: str) -> str:
          return x + "z"
  
  
      runnable = RunnableLambda(f) | g
      as_tool = runnable.as_tool()
      as_tool.invoke("b")
      ```
##### `assign(self, **kwargs: 'Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any] | Mapping[str, Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any]]') -> 'RunnableSerializable[Any, Any]'`
  Assigns new fields to the `dict` output of this `Runnable`.
  
  ```python
  from langchain_core.language_models.fake import FakeStreamingListLLM
  from langchain_core.output_parsers import StrOutputParser
  from langchain_core.prompts import SystemMessagePromptTemplate
  from langchain_core.runnables import Runnable
  from operator import itemgetter
  
  prompt = (
      SystemMessagePromptTemplate.from_template("You are a nice assistant.")
      + "{question}"
  )
  model = FakeStreamingListLLM(responses=["foo-lish"])
  
  chain: Runnable = prompt | model | {"str": StrOutputParser()}
  
  chain_with_assign = chain.assign(hello=itemgetter("str") | model)
  
  print(chain_with_assign.input_schema.model_json_schema())
  # {'title': 'PromptInput', 'type': 'object', 'properties':
  {'question': {'title': 'Question', 'type': 'string'}}}
  print(chain_with_assign.output_schema.model_json_schema())
  # {'title': 'RunnableSequenceOutput', 'type': 'object', 'properties':
  {'str': {'title': 'Str',
  'type': 'string'}, 'hello': {'title': 'Hello', 'type': 'string'}}}
  ```
  
  Args:
      **kwargs: A mapping of keys to `Runnable` or `Runnable`-like objects
          that will be invoked with the entire output dict of this `Runnable`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'kwargs': 'typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any], collections.abc.Mapping[str, typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any]]]]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `astream(self, input: 'Input', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'AsyncIterator[Output]'`
  Default implementation of `astream`, which calls `ainvoke`.
  
  Subclasses must override this method if they support streaming output.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': '-Input', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[+Output]'}
##### `astream_events(self, input: 'Any', config: 'RunnableConfig | None' = None, *, version: "Literal['v1', 'v2']" = 'v2', include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[StreamEvent]'`
  Generate a stream of events.
  
  Use to create an iterator over `StreamEvent` that provide real-time information
  about the progress of the `Runnable`, including `StreamEvent` from intermediate
  results.
  
  A `StreamEvent` is a dictionary with the following schema:
  
  - `event`: Event names are of the format:
      `on_[runnable_type]_(start|stream|end)`.
  - `name`: The name of the `Runnable` that generated the event.
  - `run_id`: Randomly generated ID associated with the given execution of the
      `Runnable` that emitted the event. A child `Runnable` that gets invoked as
      part of the execution of a parent `Runnable` is assigned its own unique ID.
  - `parent_ids`: The IDs of the parent runnables that generated the event. The
      root `Runnable` will have an empty list. The order of the parent IDs is from
      the root to the immediate parent. Only available for v2 version of the API.
      The v1 version of the API will return an empty list.
  - `tags`: The tags of the `Runnable` that generated the event.
  - `metadata`: The metadata of the `Runnable` that generated the event.
  - `data`: The data associated with the event. The contents of this field
      depend on the type of event. See the table below for more details.
  
  Below is a table that illustrates some events that might be emitted by various
  chains. Metadata fields have been omitted from the table for brevity.
  Chain definitions have been included after the table.
  
  !!! note
      This reference table is for the v2 version of the schema.
  
  | event                  | name                 | chunk                               | input                                             | output                                              |
  | ---------------------- | -------------------- | ----------------------------------- | ------------------------------------------------- | --------------------------------------------------- |
  | `on_chat_model_start`  | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   |                                                     |
  | `on_chat_model_stream` | `'[model name]'`     | `AIMessageChunk(content="hello")`   |                                                   |                                                     |
  | `on_chat_model_end`    | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   | `AIMessageChunk(content="hello world")`             |
  | `on_llm_start`         | `'[model name]'`     |                                     | `{'input': 'hello'}`                              |                                                     |
  | `on_llm_stream`        | `'[model name]'`     | `'Hello' `                          |                                                   |                                                     |
  | `on_llm_end`           | `'[model name]'`     |                                     | `'Hello human!'`                                  |                                                     |
  | `on_chain_start`       | `'format_docs'`      |                                     |                                                   |                                                     |
  | `on_chain_stream`      | `'format_docs'`      | `'hello world!, goodbye world!'`    |                                                   |                                                     |
  | `on_chain_end`         | `'format_docs'`      |                                     | `[Document(...)]`                                 | `'hello world!, goodbye world!'`                    |
  | `on_tool_start`        | `'some_tool'`        |                                     | `{"x": 1, "y": "2"}`                              |                                                     |
  | `on_tool_end`          | `'some_tool'`        |                                     |                                                   | `{"x": 1, "y": "2"}`                                |
  | `on_retriever_start`   | `'[retriever name]'` |                                     | `{"query": "hello"}`                              |                                                     |
  | `on_retriever_end`     | `'[retriever name]'` |                                     | `{"query": "hello"}`                              | `[Document(...), ..]`                               |
  | `on_prompt_start`      | `'[template_name]'`  |                                     | `{"question": "hello"}`                           |                                                     |
  | `on_prompt_end`        | `'[template_name]'`  |                                     | `{"question": "hello"}`                           | `ChatPromptValue(messages: [SystemMessage, ...])`   |
  
  In addition to the standard events, users can also dispatch custom events (see example below).
  
  Custom events will be only be surfaced with in the v2 version of the API!
  
  A custom event has following format:
  
  | Attribute   | Type   | Description                                                                                               |
  | ----------- | ------ | --------------------------------------------------------------------------------------------------------- |
  | `name`      | `str`  | A user defined name for the event.                                                                        |
  | `data`      | `Any`  | The data associated with the event. This can be anything, though we suggest making it JSON serializable.  |
  
  Here are declarations associated with the standard events shown above:
  
  `format_docs`:
  
  ```python
  def format_docs(docs: list[Document]) -> str:
      '''Format the docs.'''
      return ", ".join([doc.page_content for doc in docs])
  
  
  format_docs = RunnableLambda(format_docs)
  ```
  
  `some_tool`:
  
  ```python
  @tool
  def some_tool(x: int, y: str) -> dict:
      '''Some_tool.'''
      return {"x": x, "y": y}
  ```
  
  `prompt`:
  
  ```python
  template = ChatPromptTemplate.from_messages(
      [
          ("system", "You are Cat Agent 007"),
          ("human", "{question}"),
      ]
  ).with_config({"run_name": "my_template", "tags": ["my_template"]})
  ```
  
  !!! example
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      async def reverse(s: str) -> str:
          return s[::-1]
  
  
      chain = RunnableLambda(func=reverse)
  
      events = [
          event async for event in chain.astream_events("hello", version="v2")
      ]
  
      # Will produce the following events
      # (run_id, and parent_ids has been omitted for brevity):
      [
          {
              "data": {"input": "hello"},
              "event": "on_chain_start",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"chunk": "olleh"},
              "event": "on_chain_stream",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"output": "olleh"},
              "event": "on_chain_end",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
      ]
      ```
  
  ```python title="Dispatch custom event"
  from langchain_core.callbacks.manager import (
      adispatch_custom_event,
  )
  from langchain_core.runnables import RunnableLambda, RunnableConfig
  import asyncio
  
  
  async def slow_thing(some_input: str, config: RunnableConfig) -> str:
      """Do something that takes a long time."""
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 1 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 2 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      return "Done"
  
  slow_thing = RunnableLambda(slow_thing)
  
  async for event in slow_thing.astream_events("some_input", version="v2"):
      print(event)
  ```
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      version: The version of the schema to use, either `'v2'` or `'v1'`.
  
          Users should use `'v2'`.
  
          `'v1'` is for backwards compatibility and will be deprecated
          in `0.4.0`.
  
          No default will be assigned until the API is stabilized.
          custom events will only be surfaced in `'v2'`.
      include_names: Only include events from `Runnable` objects with matching names.
      include_types: Only include events from `Runnable` objects with matching types.
      include_tags: Only include events from `Runnable` objects with matching tags.
      exclude_names: Exclude events from `Runnable` objects with matching names.
      exclude_types: Exclude events from `Runnable` objects with matching types.
      exclude_tags: Exclude events from `Runnable` objects with matching tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
          These will be passed to `astream_log` as this implementation
          of `astream_events` is built on top of `astream_log`.
  
  Yields:
      An async stream of `StreamEvent`.
  
  Raises:
      NotImplementedError: If the version is not `'v1'` or `'v2'`.
##### `astream_log(self, input: 'Any', config: 'RunnableConfig | None' = None, *, diff: 'bool' = True, with_streamed_output_list: 'bool' = True, include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[RunLogPatch] | AsyncIterator[RunLog]'`
  Stream all output from a `Runnable`, as reported to the callback system.
  
  This includes all inner runs of LLMs, Retrievers, Tools, etc.
  
  Output is streamed as Log objects, which include a list of
  Jsonpatch ops that describe how the state of the run has changed in each
  step, and the final state of the run.
  
  The Jsonpatch ops can be applied in order to construct state.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      diff: Whether to yield diffs between each step or the current state.
      with_streamed_output_list: Whether to yield the `streamed_output` list.
      include_names: Only include logs with these names.
      include_types: Only include logs with these types.
      include_tags: Only include logs with these tags.
      exclude_names: Exclude logs with these names.
      exclude_types: Exclude logs with these types.
      exclude_tags: Exclude logs with these tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A `RunLogPatch` or `RunLog` object.
##### `atransform(self, input: 'AsyncIterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'AsyncIterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of atransform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An async iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.AsyncIterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[+Output]'}
##### `batch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs invoke in parallel using a thread pool executor.
  
  The default implementation of batch works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`. The config supports
          standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work
          to do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `batch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'Iterator[tuple[int, Output | Exception]]'`
  Run `invoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      Tuples of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `bind(self, **kwargs: 'Any') -> 'Runnable[Input, Output]'`
  Bind arguments to a `Runnable`, returning a new `Runnable`.
  
  Useful when a `Runnable` in a chain requires an argument that is not
  in the output of the previous `Runnable` or included in the user input.
  
  Args:
      **kwargs: The arguments to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the arguments bound.
  
  Example:
      ```python
      from langchain_ollama import ChatOllama
      from langchain_core.output_parsers import StrOutputParser
  
      model = ChatOllama(model="llama3.1")
  
      # Without bind
      chain = model | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two three four five.'
  
      # With bind
      chain = model.bind(stop=["three"]) | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two'
      ```
*类型提示*: {'kwargs': 'typing.Any', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}
##### `config_schema(self, *, include: 'Sequence[str] | None' = None) -> 'type[BaseModel]'`
  The type of config this `Runnable` accepts specified as a Pydantic model.
  
  To mark a field as configurable, see the `configurable_fields`
  and `configurable_alternatives` methods.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A Pydantic model that can be used to validate config.
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_config_jsonschema(self, *, include: 'Sequence[str] | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the config of the `Runnable`.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A JSON schema that represents the config of the `Runnable`.
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'dict[str, typing.Any]'}
##### `get_graph(self, config: 'RunnableConfig | None' = None) -> 'Graph'`
Return a graph representation of this `Runnable`.
##### `get_input_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the input to the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the input to the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_input_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_input_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate input to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic input schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an input schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate input.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_name(self, suffix: 'str | None' = None, *, name: 'str | None' = None) -> 'str'`
  Get the name of the `Runnable`.
  
  Args:
      suffix: An optional suffix to append to the name.
      name: An optional name to use instead of the `Runnable`'s name.
  
  Returns:
      The name of the `Runnable`.
*类型提示*: {'suffix': 'str | None', 'name': 'str | None', 'return': "<class 'str'>"}
##### `get_output_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the output of the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the output of the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_output_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_output_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate output to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic output schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an output schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate output.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_prompts(self, config: 'RunnableConfig | None' = None) -> 'list[BasePromptTemplate]'`
Return a list of prompts used by this `Runnable`.
##### `invoke(self, input: 'Any', config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Any'`
  Transform a single input into an output.
  
  Args:
      input: The input to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
  
  Returns:
      The output of the `Runnable`.
*类型提示*: {'input': 'typing.Any', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'typing.Any'}
##### `map(self) -> 'Runnable[list[Input], list[Output]]'`
  Return a new `Runnable` that maps a list of inputs to a list of outputs.
  
  Calls `invoke` with each input.
  
  Returns:
      A new `Runnable` that maps a list of inputs to a list of outputs.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def _lambda(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(_lambda)
      print(runnable.map().invoke([1, 2, 3]))  # [2, 3, 4]
      ```
*类型提示*: {'return': 'langchain_core.runnables.base.Runnable[list[-Input], list[+Output]]'}
##### `pick(self, keys: 'str | list[str]') -> 'RunnableSerializable[Any, Any]'`
  Pick keys from the output `dict` of this `Runnable`.
  
  !!! example "Pick a single key"
  
      ```python
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
      chain = RunnableMap(str=as_str, json=as_json)
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3]}
  
      json_only_chain = chain.pick("json")
      json_only_chain.invoke("[1, 2, 3]")
      # -> [1, 2, 3]
      ```
  
  !!! example "Pick a list of keys"
  
      ```python
      from typing import Any
  
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
  
  
      def as_bytes(x: Any) -> bytes:
          return bytes(x, "utf-8")
  
  
      chain = RunnableMap(
          str=as_str, json=as_json, bytes=RunnableLambda(as_bytes)
      )
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
  
      json_and_bytes_chain = chain.pick(["json", "bytes"])
      json_and_bytes_chain.invoke("[1, 2, 3]")
      # -> {"json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
      ```
  
  Args:
      keys: A key or list of keys to pick from the output dict.
  
  Returns:
      a new `Runnable`.
*类型提示*: {'keys': 'str | list[str]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `pipe(self, *others: 'Runnable[Any, Other] | Callable[[Any], Other]', name: 'str | None' = None) -> 'RunnableSerializable[Input, Other]'`
  Pipe `Runnable` objects.
  
  Compose this `Runnable` with `Runnable`-like objects to make a
  `RunnableSequence`.
  
  Equivalent to `RunnableSequence(self, *others)` or `self | others[0] | ...`
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      def mul_two(x: int) -> int:
          return x * 2
  
  
      runnable_1 = RunnableLambda(add_one)
      runnable_2 = RunnableLambda(mul_two)
      sequence = runnable_1.pipe(runnable_2)
      # Or equivalently:
      # sequence = runnable_1 | runnable_2
      # sequence = RunnableSequence(first=runnable_1, last=runnable_2)
      sequence.invoke(1)
      await sequence.ainvoke(1)
      # -> 4
  
      sequence.batch([1, 2, 3])
      await sequence.abatch([1, 2, 3])
      # -> [4, 6, 8]
      ```
  
  Args:
      *others: Other `Runnable` or `Runnable`-like objects to compose
      name: An optional name for the resulting `RunnableSequence`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'others': 'typing.Union[langchain_core.runnables.base.Runnable[typing.Any, ~Other], collections.abc.Callable[[typing.Any], ~Other]]', 'name': 'str | None', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[TypeVar, TypeVar]'>"}
##### `stream(self, input: 'Input', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'Iterator[Output]'`
  Default implementation of `stream`, which calls `invoke`.
  
  Subclasses must override this method if they support streaming output.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': '-Input', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[+Output]'}
##### `transform(self, input: 'Iterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'Iterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of transform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.Iterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[+Output]'}
##### `with_alisteners(self, *, on_start: 'AsyncListener | None' = None, on_end: 'AsyncListener | None' = None, on_error: 'AsyncListener | None' = None) -> 'Runnable[Input, Output]'`
  Bind async lifecycle listeners to a `Runnable`.
  
  Returns a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called asynchronously before the `Runnable` starts running,
          with the `Run` object.
      on_end: Called asynchronously after the `Runnable` finishes running,
          with the `Run` object.
      on_error: Called asynchronously if the `Runnable` throws an error,
          with the `Run` object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda, Runnable
      from datetime import datetime, timezone
      import time
      import asyncio
  
  
      def format_t(timestamp: float) -> str:
          return datetime.fromtimestamp(timestamp, tz=timezone.utc).isoformat()
  
  
      async def test_runnable(time_to_sleep: int):
          print(f"Runnable[{time_to_sleep}s]: starts at {format_t(time.time())}")
          await asyncio.sleep(time_to_sleep)
          print(f"Runnable[{time_to_sleep}s]: ends at {format_t(time.time())}")
  
  
      async def fn_start(run_obj: Runnable):
          print(f"on start callback starts at {format_t(time.time())}")
          await asyncio.sleep(3)
          print(f"on start callback ends at {format_t(time.time())}")
  
  
      async def fn_end(run_obj: Runnable):
          print(f"on end callback starts at {format_t(time.time())}")
          await asyncio.sleep(2)
          print(f"on end callback ends at {format_t(time.time())}")
  
  
      runnable = RunnableLambda(test_runnable).with_alisteners(
          on_start=fn_start, on_end=fn_end
      )
  
  
      async def concurrent_runs():
          await asyncio.gather(runnable.ainvoke(2), runnable.ainvoke(3))
  
  
      asyncio.run(concurrent_runs())
      # Result:
      # on start callback starts at 2025-03-01T07:05:22.875378+00:00
      # on start callback starts at 2025-03-01T07:05:22.875495+00:00
      # on start callback ends at 2025-03-01T07:05:25.878862+00:00
      # on start callback ends at 2025-03-01T07:05:25.878947+00:00
      # Runnable[2s]: starts at 2025-03-01T07:05:25.879392+00:00
      # Runnable[3s]: starts at 2025-03-01T07:05:25.879804+00:00
      # Runnable[2s]: ends at 2025-03-01T07:05:27.881998+00:00
      # on end callback starts at 2025-03-01T07:05:27.882360+00:00
      # Runnable[3s]: ends at 2025-03-01T07:05:28.881737+00:00
      # on end callback starts at 2025-03-01T07:05:28.882428+00:00
      # on end callback ends at 2025-03-01T07:05:29.883893+00:00
      # on end callback ends at 2025-03-01T07:05:30.884831+00:00
      ```
##### `with_config(self, config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Runnable[Input, Output]'`
  Bind config to a `Runnable`, returning a new `Runnable`.
  
  Args:
      config: The config to bind to the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A new `Runnable` with the config bound.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}
##### `with_fallbacks(self, fallbacks: 'Sequence[Runnable[Input, Output]]', *, exceptions_to_handle: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), exception_key: 'str | None' = None) -> 'RunnableWithFallbacksT[Input, Output]'`
  Add fallbacks to a `Runnable`, returning a new `Runnable`.
  
  The new `Runnable` will try the original `Runnable`, and then each fallback
  in order, upon failures.
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
  
  Example:
      ```python
      from typing import Iterator
  
      from langchain_core.runnables import RunnableGenerator
  
  
      def _generate_immediate_error(input: Iterator) -> Iterator[str]:
          raise ValueError()
          yield ""
  
  
      def _generate(input: Iterator) -> Iterator[str]:
          yield from "foo bar"
  
  
      runnable = RunnableGenerator(_generate_immediate_error).with_fallbacks(
          [RunnableGenerator(_generate)]
      )
      print("".join(runnable.stream({})))  # foo bar
      ```
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
##### `with_listeners(self, *, on_start: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_end: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_error: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None) -> 'Runnable[Input, Output]'`
  Bind lifecycle listeners to a `Runnable`, returning a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called before the `Runnable` starts running, with the `Run`
          object.
      on_end: Called after the `Runnable` finishes running, with the `Run`
          object.
      on_error: Called if the `Runnable` throws an error, with the `Run`
          object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
      from langchain_core.tracers.schemas import Run
  
      import time
  
  
      def test_runnable(time_to_sleep: int):
          time.sleep(time_to_sleep)
  
  
      def fn_start(run_obj: Run):
          print("start_time:", run_obj.start_time)
  
  
      def fn_end(run_obj: Run):
          print("end_time:", run_obj.end_time)
  
  
      chain = RunnableLambda(test_runnable).with_listeners(
          on_start=fn_start, on_end=fn_end
      )
      chain.invoke(2)
      ```
##### `with_retry(self, *, retry_if_exception_type: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), wait_exponential_jitter: 'bool' = True, exponential_jitter_params: 'ExponentialJitterParams | None' = None, stop_after_attempt: 'int' = 3) -> 'Runnable[Input, Output]'`
  Create a new `Runnable` that retries the original `Runnable` on exceptions.
  
  Args:
      retry_if_exception_type: A tuple of exception types to retry on.
      wait_exponential_jitter: Whether to add jitter to the wait
          time between retries.
      stop_after_attempt: The maximum number of attempts to make before
          giving up.
      exponential_jitter_params: Parameters for
          `tenacity.wait_exponential_jitter`. Namely: `initial`, `max`,
          `exp_base`, and `jitter` (all `float` values).
  
  Returns:
      A new `Runnable` that retries the original `Runnable` on exceptions.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
      count = 0
  
  
      def _lambda(x: int) -> None:
          global count
          count = count + 1
          if x == 1:
              raise ValueError("x is 1")
          else:
              pass
  
  
      runnable = RunnableLambda(_lambda)
      try:
          runnable.with_retry(
              stop_after_attempt=2,
              retry_if_exception_type=(ValueError,),
          ).invoke(1)
      except ValueError:
          pass
  
      assert count == 2
      ```
##### `with_types(self, *, input_type: 'type[Input] | None' = None, output_type: 'type[Output] | None' = None) -> 'Runnable[Input, Output]'`
  Bind input and output types to a `Runnable`, returning a new `Runnable`.
  
  Args:
      input_type: The input type to bind to the `Runnable`.
      output_type: The output type to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the types bound.
*类型提示*: {'input_type': 'type[-Input] | None', 'output_type': 'type[+Output] | None', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}

######## 类: `ToolRuntime`(Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  Runtime context automatically injected into tools.
  
  When a tool function has a parameter named `tool_runtime` with type hint
  `ToolRuntime`, the tool execution system will automatically inject an instance
  containing:
  
  - `state`: The current graph state
  - `tool_call_id`: The ID of the current tool call
  - `config`: `RunnableConfig` for the current execution
  - `context`: Runtime context (from langgraph `Runtime`)
  - `store`: `BaseStore` instance for persistent storage (from langgraph `Runtime`)
  - `stream_writer`: `StreamWriter` for streaming output (from langgraph `Runtime`)
  
  No `Annotated` wrapper is needed - just use `runtime: ToolRuntime`
  as a parameter.
  
  Example:
      ```python
      from langchain_core.tools import tool
      from langchain.tools import ToolRuntime
  
      @tool
      def my_tool(x: int, runtime: ToolRuntime) -> str:
          """Tool that accesses runtime context."""
          # Access state
          messages = tool_runtime.state["messages"]
  
          # Access tool_call_id
          print(f"Tool call ID: {tool_runtime.tool_call_id}")
  
          # Access config
          print(f"Run ID: {tool_runtime.config.get('run_id')}")
  
          # Access runtime context
          user_id = tool_runtime.context.get("user_id")
  
          # Access store
          tool_runtime.store.put(("metrics",), "count", 1)
  
          # Stream output
          tool_runtime.stream_writer.write("Processing...")
  
          return f"Processed {x}"
      ```
  
  !!! note
      This is a marker class used for type checking and detection.
      The actual runtime object will be constructed during tool execution.


## 函数
######## 函数: `msg_content_output`
**签名**: `msg_content_output(output: 'Any') -> 'str | list[dict]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  Convert tool output to `ToolMessage` content format.
  
  Handles `str`, `list[dict]` (content blocks), and arbitrary objects by attempting
  JSON serialization with fallback to str().
  
  Args:
      output: Tool execution output of any type.
  
  Returns:
      String or list of content blocks suitable for `ToolMessage.content`.

**类型提示**:
- `output`: typing.Any
- `return`: str | list[dict]

######## 函数: `tools_condition`
**签名**: `tools_condition(state: 'list[AnyMessage] | dict[str, Any] | BaseModel', messages_key: 'str' = 'messages') -> "Literal['tools', '__end__']"`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  Conditional routing function for tool-calling workflows.
  
  This utility function implements the standard conditional logic for ReAct-style
  agents: if the last `AIMessage` contains tool calls, route to the tool execution
  node; otherwise, end the workflow. This pattern is fundamental to most tool-calling
  agent architectures.
  
  The function handles multiple state formats commonly used in LangGraph applications,
  making it flexible for different graph designs while maintaining consistent behavior.
  
  Args:
      state: The current graph state to examine for tool calls. Supported formats:
          - Dictionary containing a messages key (for `StateGraph`)
          - `BaseModel` instance with a messages attribute
      messages_key: The key or attribute name containing the message list in the state.
          This allows customization for graphs using different state schemas.
  
  Returns:
      Either `'tools'` if tool calls are present in the last `AIMessage`, or `'__end__'`
          to terminate the workflow. These are the standard routing destinations for
          tool-calling conditional edges.
  
  Raises:
      ValueError: If no messages can be found in the provided state format.
  
  Example:
      Basic usage in a ReAct agent:
  
      ```python
      from langgraph.graph import StateGraph
      from langchain.tools import ToolNode
      from langchain.tools.tool_node import tools_condition
      from typing_extensions import TypedDict
  
  
      class State(TypedDict):
          messages: list
  
  
      graph = StateGraph(State)
      graph.add_node("llm", call_model)
      graph.add_node("tools", ToolNode([my_tool]))
      graph.add_conditional_edges(
          "llm",
          tools_condition,  # Routes to "tools" or "__end__"
          {"tools": "tools", "__end__": "__end__"},
      )
      ```
  
      Custom messages key:
  
      ```python
      def custom_condition(state):
          return tools_condition(state, messages_key="chat_history")
      ```
  
  !!! note
      This function is designed to work seamlessly with `ToolNode` and standard
      LangGraph patterns. It expects the last message to be an `AIMessage` when
      tool calls are present, which is the standard output format for tool-calling
      language models.

**类型提示**:
- `state`: list[typing.Union[langchain_core.messages.ai.AIMessage, langchain_core.messages.human.HumanMessage, langchain_core.messages.chat.ChatMessage, langchain_core.messages.system.SystemMessage, langchain_core.messages.function.FunctionMessage, langchain_core.messages.tool.ToolMessage, langchain_core.messages.ai.AIMessageChunk, langchain_core.messages.human.HumanMessageChunk, langchain_core.messages.chat.ChatMessageChunk, langchain_core.messages.system.SystemMessageChunk, langchain_core.messages.function.FunctionMessageChunk, langchain_core.messages.tool.ToolMessageChunk]] | dict[str, typing.Any] | pydantic.main.BaseModel
- `messages_key`: <class 'str'>
- `return`: typing.Literal['tools', '__end__']


## 常量
- `ContextT` (TypeVar): ~ContextT
- `StateT` (TypeVar): ~StateT
###### 模块: `langgraph.prebuilt.tool_validator`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_validator.py`

**描述**:
  This module provides a ValidationNode class that can be used to validate tool calls
  in a langchain graph. It applies a pydantic schema to tool_calls in the models' outputs,
  and returns a ToolMessage with the validated content. If the schema is not valid, it
  returns a ToolMessage with the error message. The ValidationNode can be used in a
  StateGraph with a "messages" key. If multiple tool calls are requested, they will be run in parallel.


## 类
######## 类: `ValidationNode`(RunnableCallable)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_validator.py`

**描述**:
  A node that validates all tools requests from the last `AIMessage`.
  
  It can be used either in `StateGraph` with a `'messages'` key.
  
  !!! note
  
      This node does not actually **run** the tools, it only validates the tool calls,
      which is useful for extraction and other use cases where you need to generate
      structured output that conforms to a complex schema without losing the original
      messages and tool IDs (for use in multi-turn conversations).
  
  Returns:
      (Union[Dict[str, List[ToolMessage]], Sequence[ToolMessage]]): A list of
          `ToolMessage` objects with the validated content or error messages.
  
  Example:
      ```python title="Example usage for re-prompting the model to generate a valid response:"
      from typing import Literal, Annotated
      from typing_extensions import TypedDict
  
      from langchain_anthropic import ChatAnthropic
      from pydantic import BaseModel, field_validator
  
      from langgraph.graph import END, START, StateGraph
      from langgraph.prebuilt import ValidationNode
      from langgraph.graph.message import add_messages
  
      class SelectNumber(BaseModel):
          a: int
  
          @field_validator("a")
          def a_must_be_meaningful(cls, v):
              if v != 37:
                  raise ValueError("Only 37 is allowed")
              return v
  
      builder = StateGraph(Annotated[list, add_messages])
      llm = ChatAnthropic(model="claude-3-5-haiku-latest").bind_tools([SelectNumber])
      builder.add_node("model", llm)
      builder.add_node("validation", ValidationNode([SelectNumber]))
      builder.add_edge(START, "model")
  
      def should_validate(state: list) -> Literal["validation", "__end__"]:
          if state[-1].tool_calls:
              return "validation"
          return END
  
      builder.add_conditional_edges("model", should_validate)
  
      def should_reprompt(state: list) -> Literal["model", "__end__"]:
          for msg in state[::-1]:
              # None of the tool calls were errors
              if msg.type == "ai":
                  return END
              if msg.additional_kwargs.get("is_error"):
                  return "model"
          return END
  
      builder.add_conditional_edges("validation", should_reprompt)
  
      graph = builder.compile()
      res = graph.invoke(("user", "Select a number, any number"))
      # Show the retry logic
      for msg in res:
          msg.pretty_print()
      ```

**特性 (Properties)**:
- `InputType` -   Input type.
  
          The type of input this `Runnable` accepts specified as a type annotation.
  
          Raises:
              TypeError: If the input type cannot be inferred.
- `OutputType` -   Output Type.
  
          The type of output this `Runnable` produces specified as a type annotation.
  
          Raises:
              TypeError: If the output type cannot be inferred.
- `config_specs` - List configurable fields for this `Runnable`.
- `input_schema` - The type of input this `Runnable` accepts specified as a Pydantic model.
- `output_schema` -   Output schema.
  
          The type of output this `Runnable` produces specified as a Pydantic model.

**方法**:
##### `abatch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs `ainvoke` in parallel using `asyncio.gather`.
  
  The default implementation of `batch` works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `abatch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'AsyncIterator[tuple[int, Output | Exception]]'`
  Run `ainvoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A tuple of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `ainvoke(self, input: 'Any', config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Any'`
  Transform a single input into an output.
  
  Args:
      input: The input to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
  
  Returns:
      The output of the `Runnable`.
*类型提示*: {'input': 'typing.Any', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'typing.Any'}
##### `as_tool(self, args_schema: 'type[BaseModel] | None' = None, *, name: 'str | None' = None, description: 'str | None' = None, arg_types: 'dict[str, type] | None' = None) -> 'BaseTool'`
  .. beta::
     This API is in beta and may change in the future.
  
  Create a `BaseTool` from a `Runnable`.
  
  `as_tool` will instantiate a `BaseTool` with a name, description, and
  `args_schema` from a `Runnable`. Where possible, schemas are inferred
  from `runnable.get_input_schema`.
  
  Alternatively (e.g., if the `Runnable` takes a dict as input and the specific
  `dict` keys are not typed), the schema can be specified directly with
  `args_schema`.
  
  You can also pass `arg_types` to just specify the required arguments and their
  types.
  
  Args:
      args_schema: The schema for the tool.
      name: The name of the tool.
      description: The description of the tool.
      arg_types: A dictionary of argument names to types.
  
  Returns:
      A `BaseTool` instance.
  
  !!! example "`TypedDict` input"
  
      ```python
      from typing_extensions import TypedDict
      from langchain_core.runnables import RunnableLambda
  
  
      class Args(TypedDict):
          a: int
          b: list[int]
  
  
      def f(x: Args) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool()
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `args_schema`"
  
      ```python
      from typing import Any
      from pydantic import BaseModel, Field
      from langchain_core.runnables import RunnableLambda
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
      class FSchema(BaseModel):
          """Apply a function to an integer and list of integers."""
  
          a: int = Field(..., description="Integer")
          b: list[int] = Field(..., description="List of ints")
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(FSchema)
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `arg_types`"
  
      ```python
      from typing import Any
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(arg_types={"a": int, "b": list[int]})
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`str` input"
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: str) -> str:
          return x + "a"
  
  
      def g(x: str) -> str:
          return x + "z"
  
  
      runnable = RunnableLambda(f) | g
      as_tool = runnable.as_tool()
      as_tool.invoke("b")
      ```
##### `assign(self, **kwargs: 'Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any] | Mapping[str, Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any]]') -> 'RunnableSerializable[Any, Any]'`
  Assigns new fields to the `dict` output of this `Runnable`.
  
  ```python
  from langchain_core.language_models.fake import FakeStreamingListLLM
  from langchain_core.output_parsers import StrOutputParser
  from langchain_core.prompts import SystemMessagePromptTemplate
  from langchain_core.runnables import Runnable
  from operator import itemgetter
  
  prompt = (
      SystemMessagePromptTemplate.from_template("You are a nice assistant.")
      + "{question}"
  )
  model = FakeStreamingListLLM(responses=["foo-lish"])
  
  chain: Runnable = prompt | model | {"str": StrOutputParser()}
  
  chain_with_assign = chain.assign(hello=itemgetter("str") | model)
  
  print(chain_with_assign.input_schema.model_json_schema())
  # {'title': 'PromptInput', 'type': 'object', 'properties':
  {'question': {'title': 'Question', 'type': 'string'}}}
  print(chain_with_assign.output_schema.model_json_schema())
  # {'title': 'RunnableSequenceOutput', 'type': 'object', 'properties':
  {'str': {'title': 'Str',
  'type': 'string'}, 'hello': {'title': 'Hello', 'type': 'string'}}}
  ```
  
  Args:
      **kwargs: A mapping of keys to `Runnable` or `Runnable`-like objects
          that will be invoked with the entire output dict of this `Runnable`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'kwargs': 'typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any], collections.abc.Mapping[str, typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any]]]]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `astream(self, input: 'Input', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'AsyncIterator[Output]'`
  Default implementation of `astream`, which calls `ainvoke`.
  
  Subclasses must override this method if they support streaming output.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': '-Input', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[+Output]'}
##### `astream_events(self, input: 'Any', config: 'RunnableConfig | None' = None, *, version: "Literal['v1', 'v2']" = 'v2', include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[StreamEvent]'`
  Generate a stream of events.
  
  Use to create an iterator over `StreamEvent` that provide real-time information
  about the progress of the `Runnable`, including `StreamEvent` from intermediate
  results.
  
  A `StreamEvent` is a dictionary with the following schema:
  
  - `event`: Event names are of the format:
      `on_[runnable_type]_(start|stream|end)`.
  - `name`: The name of the `Runnable` that generated the event.
  - `run_id`: Randomly generated ID associated with the given execution of the
      `Runnable` that emitted the event. A child `Runnable` that gets invoked as
      part of the execution of a parent `Runnable` is assigned its own unique ID.
  - `parent_ids`: The IDs of the parent runnables that generated the event. The
      root `Runnable` will have an empty list. The order of the parent IDs is from
      the root to the immediate parent. Only available for v2 version of the API.
      The v1 version of the API will return an empty list.
  - `tags`: The tags of the `Runnable` that generated the event.
  - `metadata`: The metadata of the `Runnable` that generated the event.
  - `data`: The data associated with the event. The contents of this field
      depend on the type of event. See the table below for more details.
  
  Below is a table that illustrates some events that might be emitted by various
  chains. Metadata fields have been omitted from the table for brevity.
  Chain definitions have been included after the table.
  
  !!! note
      This reference table is for the v2 version of the schema.
  
  | event                  | name                 | chunk                               | input                                             | output                                              |
  | ---------------------- | -------------------- | ----------------------------------- | ------------------------------------------------- | --------------------------------------------------- |
  | `on_chat_model_start`  | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   |                                                     |
  | `on_chat_model_stream` | `'[model name]'`     | `AIMessageChunk(content="hello")`   |                                                   |                                                     |
  | `on_chat_model_end`    | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   | `AIMessageChunk(content="hello world")`             |
  | `on_llm_start`         | `'[model name]'`     |                                     | `{'input': 'hello'}`                              |                                                     |
  | `on_llm_stream`        | `'[model name]'`     | `'Hello' `                          |                                                   |                                                     |
  | `on_llm_end`           | `'[model name]'`     |                                     | `'Hello human!'`                                  |                                                     |
  | `on_chain_start`       | `'format_docs'`      |                                     |                                                   |                                                     |
  | `on_chain_stream`      | `'format_docs'`      | `'hello world!, goodbye world!'`    |                                                   |                                                     |
  | `on_chain_end`         | `'format_docs'`      |                                     | `[Document(...)]`                                 | `'hello world!, goodbye world!'`                    |
  | `on_tool_start`        | `'some_tool'`        |                                     | `{"x": 1, "y": "2"}`                              |                                                     |
  | `on_tool_end`          | `'some_tool'`        |                                     |                                                   | `{"x": 1, "y": "2"}`                                |
  | `on_retriever_start`   | `'[retriever name]'` |                                     | `{"query": "hello"}`                              |                                                     |
  | `on_retriever_end`     | `'[retriever name]'` |                                     | `{"query": "hello"}`                              | `[Document(...), ..]`                               |
  | `on_prompt_start`      | `'[template_name]'`  |                                     | `{"question": "hello"}`                           |                                                     |
  | `on_prompt_end`        | `'[template_name]'`  |                                     | `{"question": "hello"}`                           | `ChatPromptValue(messages: [SystemMessage, ...])`   |
  
  In addition to the standard events, users can also dispatch custom events (see example below).
  
  Custom events will be only be surfaced with in the v2 version of the API!
  
  A custom event has following format:
  
  | Attribute   | Type   | Description                                                                                               |
  | ----------- | ------ | --------------------------------------------------------------------------------------------------------- |
  | `name`      | `str`  | A user defined name for the event.                                                                        |
  | `data`      | `Any`  | The data associated with the event. This can be anything, though we suggest making it JSON serializable.  |
  
  Here are declarations associated with the standard events shown above:
  
  `format_docs`:
  
  ```python
  def format_docs(docs: list[Document]) -> str:
      '''Format the docs.'''
      return ", ".join([doc.page_content for doc in docs])
  
  
  format_docs = RunnableLambda(format_docs)
  ```
  
  `some_tool`:
  
  ```python
  @tool
  def some_tool(x: int, y: str) -> dict:
      '''Some_tool.'''
      return {"x": x, "y": y}
  ```
  
  `prompt`:
  
  ```python
  template = ChatPromptTemplate.from_messages(
      [
          ("system", "You are Cat Agent 007"),
          ("human", "{question}"),
      ]
  ).with_config({"run_name": "my_template", "tags": ["my_template"]})
  ```
  
  !!! example
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      async def reverse(s: str) -> str:
          return s[::-1]
  
  
      chain = RunnableLambda(func=reverse)
  
      events = [
          event async for event in chain.astream_events("hello", version="v2")
      ]
  
      # Will produce the following events
      # (run_id, and parent_ids has been omitted for brevity):
      [
          {
              "data": {"input": "hello"},
              "event": "on_chain_start",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"chunk": "olleh"},
              "event": "on_chain_stream",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"output": "olleh"},
              "event": "on_chain_end",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
      ]
      ```
  
  ```python title="Dispatch custom event"
  from langchain_core.callbacks.manager import (
      adispatch_custom_event,
  )
  from langchain_core.runnables import RunnableLambda, RunnableConfig
  import asyncio
  
  
  async def slow_thing(some_input: str, config: RunnableConfig) -> str:
      """Do something that takes a long time."""
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 1 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 2 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      return "Done"
  
  slow_thing = RunnableLambda(slow_thing)
  
  async for event in slow_thing.astream_events("some_input", version="v2"):
      print(event)
  ```
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      version: The version of the schema to use, either `'v2'` or `'v1'`.
  
          Users should use `'v2'`.
  
          `'v1'` is for backwards compatibility and will be deprecated
          in `0.4.0`.
  
          No default will be assigned until the API is stabilized.
          custom events will only be surfaced in `'v2'`.
      include_names: Only include events from `Runnable` objects with matching names.
      include_types: Only include events from `Runnable` objects with matching types.
      include_tags: Only include events from `Runnable` objects with matching tags.
      exclude_names: Exclude events from `Runnable` objects with matching names.
      exclude_types: Exclude events from `Runnable` objects with matching types.
      exclude_tags: Exclude events from `Runnable` objects with matching tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
          These will be passed to `astream_log` as this implementation
          of `astream_events` is built on top of `astream_log`.
  
  Yields:
      An async stream of `StreamEvent`.
  
  Raises:
      NotImplementedError: If the version is not `'v1'` or `'v2'`.
##### `astream_log(self, input: 'Any', config: 'RunnableConfig | None' = None, *, diff: 'bool' = True, with_streamed_output_list: 'bool' = True, include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[RunLogPatch] | AsyncIterator[RunLog]'`
  Stream all output from a `Runnable`, as reported to the callback system.
  
  This includes all inner runs of LLMs, Retrievers, Tools, etc.
  
  Output is streamed as Log objects, which include a list of
  Jsonpatch ops that describe how the state of the run has changed in each
  step, and the final state of the run.
  
  The Jsonpatch ops can be applied in order to construct state.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      diff: Whether to yield diffs between each step or the current state.
      with_streamed_output_list: Whether to yield the `streamed_output` list.
      include_names: Only include logs with these names.
      include_types: Only include logs with these types.
      include_tags: Only include logs with these tags.
      exclude_names: Exclude logs with these names.
      exclude_types: Exclude logs with these types.
      exclude_tags: Exclude logs with these tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A `RunLogPatch` or `RunLog` object.
##### `atransform(self, input: 'AsyncIterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'AsyncIterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of atransform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An async iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.AsyncIterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[+Output]'}
##### `batch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs invoke in parallel using a thread pool executor.
  
  The default implementation of batch works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`. The config supports
          standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work
          to do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `batch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'Iterator[tuple[int, Output | Exception]]'`
  Run `invoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      Tuples of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `bind(self, **kwargs: 'Any') -> 'Runnable[Input, Output]'`
  Bind arguments to a `Runnable`, returning a new `Runnable`.
  
  Useful when a `Runnable` in a chain requires an argument that is not
  in the output of the previous `Runnable` or included in the user input.
  
  Args:
      **kwargs: The arguments to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the arguments bound.
  
  Example:
      ```python
      from langchain_ollama import ChatOllama
      from langchain_core.output_parsers import StrOutputParser
  
      model = ChatOllama(model="llama3.1")
  
      # Without bind
      chain = model | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two three four five.'
  
      # With bind
      chain = model.bind(stop=["three"]) | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two'
      ```
*类型提示*: {'kwargs': 'typing.Any', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}
##### `config_schema(self, *, include: 'Sequence[str] | None' = None) -> 'type[BaseModel]'`
  The type of config this `Runnable` accepts specified as a Pydantic model.
  
  To mark a field as configurable, see the `configurable_fields`
  and `configurable_alternatives` methods.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A Pydantic model that can be used to validate config.
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_config_jsonschema(self, *, include: 'Sequence[str] | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the config of the `Runnable`.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A JSON schema that represents the config of the `Runnable`.
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'dict[str, typing.Any]'}
##### `get_graph(self, config: 'RunnableConfig | None' = None) -> 'Graph'`
Return a graph representation of this `Runnable`.
##### `get_input_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the input to the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the input to the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_input_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_input_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate input to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic input schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an input schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate input.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_name(self, suffix: 'str | None' = None, *, name: 'str | None' = None) -> 'str'`
  Get the name of the `Runnable`.
  
  Args:
      suffix: An optional suffix to append to the name.
      name: An optional name to use instead of the `Runnable`'s name.
  
  Returns:
      The name of the `Runnable`.
*类型提示*: {'suffix': 'str | None', 'name': 'str | None', 'return': "<class 'str'>"}
##### `get_output_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the output of the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the output of the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_output_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_output_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate output to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic output schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an output schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate output.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_prompts(self, config: 'RunnableConfig | None' = None) -> 'list[BasePromptTemplate]'`
Return a list of prompts used by this `Runnable`.
##### `invoke(self, input: 'Any', config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Any'`
  Transform a single input into an output.
  
  Args:
      input: The input to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
  
  Returns:
      The output of the `Runnable`.
*类型提示*: {'input': 'typing.Any', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'typing.Any'}
##### `map(self) -> 'Runnable[list[Input], list[Output]]'`
  Return a new `Runnable` that maps a list of inputs to a list of outputs.
  
  Calls `invoke` with each input.
  
  Returns:
      A new `Runnable` that maps a list of inputs to a list of outputs.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def _lambda(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(_lambda)
      print(runnable.map().invoke([1, 2, 3]))  # [2, 3, 4]
      ```
*类型提示*: {'return': 'langchain_core.runnables.base.Runnable[list[-Input], list[+Output]]'}
##### `pick(self, keys: 'str | list[str]') -> 'RunnableSerializable[Any, Any]'`
  Pick keys from the output `dict` of this `Runnable`.
  
  !!! example "Pick a single key"
  
      ```python
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
      chain = RunnableMap(str=as_str, json=as_json)
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3]}
  
      json_only_chain = chain.pick("json")
      json_only_chain.invoke("[1, 2, 3]")
      # -> [1, 2, 3]
      ```
  
  !!! example "Pick a list of keys"
  
      ```python
      from typing import Any
  
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
  
  
      def as_bytes(x: Any) -> bytes:
          return bytes(x, "utf-8")
  
  
      chain = RunnableMap(
          str=as_str, json=as_json, bytes=RunnableLambda(as_bytes)
      )
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
  
      json_and_bytes_chain = chain.pick(["json", "bytes"])
      json_and_bytes_chain.invoke("[1, 2, 3]")
      # -> {"json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
      ```
  
  Args:
      keys: A key or list of keys to pick from the output dict.
  
  Returns:
      a new `Runnable`.
*类型提示*: {'keys': 'str | list[str]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `pipe(self, *others: 'Runnable[Any, Other] | Callable[[Any], Other]', name: 'str | None' = None) -> 'RunnableSerializable[Input, Other]'`
  Pipe `Runnable` objects.
  
  Compose this `Runnable` with `Runnable`-like objects to make a
  `RunnableSequence`.
  
  Equivalent to `RunnableSequence(self, *others)` or `self | others[0] | ...`
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      def mul_two(x: int) -> int:
          return x * 2
  
  
      runnable_1 = RunnableLambda(add_one)
      runnable_2 = RunnableLambda(mul_two)
      sequence = runnable_1.pipe(runnable_2)
      # Or equivalently:
      # sequence = runnable_1 | runnable_2
      # sequence = RunnableSequence(first=runnable_1, last=runnable_2)
      sequence.invoke(1)
      await sequence.ainvoke(1)
      # -> 4
  
      sequence.batch([1, 2, 3])
      await sequence.abatch([1, 2, 3])
      # -> [4, 6, 8]
      ```
  
  Args:
      *others: Other `Runnable` or `Runnable`-like objects to compose
      name: An optional name for the resulting `RunnableSequence`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'others': 'typing.Union[langchain_core.runnables.base.Runnable[typing.Any, ~Other], collections.abc.Callable[[typing.Any], ~Other]]', 'name': 'str | None', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[TypeVar, TypeVar]'>"}
##### `stream(self, input: 'Input', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'Iterator[Output]'`
  Default implementation of `stream`, which calls `invoke`.
  
  Subclasses must override this method if they support streaming output.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': '-Input', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[+Output]'}
##### `transform(self, input: 'Iterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'Iterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of transform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.Iterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[+Output]'}
##### `with_alisteners(self, *, on_start: 'AsyncListener | None' = None, on_end: 'AsyncListener | None' = None, on_error: 'AsyncListener | None' = None) -> 'Runnable[Input, Output]'`
  Bind async lifecycle listeners to a `Runnable`.
  
  Returns a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called asynchronously before the `Runnable` starts running,
          with the `Run` object.
      on_end: Called asynchronously after the `Runnable` finishes running,
          with the `Run` object.
      on_error: Called asynchronously if the `Runnable` throws an error,
          with the `Run` object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda, Runnable
      from datetime import datetime, timezone
      import time
      import asyncio
  
  
      def format_t(timestamp: float) -> str:
          return datetime.fromtimestamp(timestamp, tz=timezone.utc).isoformat()
  
  
      async def test_runnable(time_to_sleep: int):
          print(f"Runnable[{time_to_sleep}s]: starts at {format_t(time.time())}")
          await asyncio.sleep(time_to_sleep)
          print(f"Runnable[{time_to_sleep}s]: ends at {format_t(time.time())}")
  
  
      async def fn_start(run_obj: Runnable):
          print(f"on start callback starts at {format_t(time.time())}")
          await asyncio.sleep(3)
          print(f"on start callback ends at {format_t(time.time())}")
  
  
      async def fn_end(run_obj: Runnable):
          print(f"on end callback starts at {format_t(time.time())}")
          await asyncio.sleep(2)
          print(f"on end callback ends at {format_t(time.time())}")
  
  
      runnable = RunnableLambda(test_runnable).with_alisteners(
          on_start=fn_start, on_end=fn_end
      )
  
  
      async def concurrent_runs():
          await asyncio.gather(runnable.ainvoke(2), runnable.ainvoke(3))
  
  
      asyncio.run(concurrent_runs())
      # Result:
      # on start callback starts at 2025-03-01T07:05:22.875378+00:00
      # on start callback starts at 2025-03-01T07:05:22.875495+00:00
      # on start callback ends at 2025-03-01T07:05:25.878862+00:00
      # on start callback ends at 2025-03-01T07:05:25.878947+00:00
      # Runnable[2s]: starts at 2025-03-01T07:05:25.879392+00:00
      # Runnable[3s]: starts at 2025-03-01T07:05:25.879804+00:00
      # Runnable[2s]: ends at 2025-03-01T07:05:27.881998+00:00
      # on end callback starts at 2025-03-01T07:05:27.882360+00:00
      # Runnable[3s]: ends at 2025-03-01T07:05:28.881737+00:00
      # on end callback starts at 2025-03-01T07:05:28.882428+00:00
      # on end callback ends at 2025-03-01T07:05:29.883893+00:00
      # on end callback ends at 2025-03-01T07:05:30.884831+00:00
      ```
##### `with_config(self, config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Runnable[Input, Output]'`
  Bind config to a `Runnable`, returning a new `Runnable`.
  
  Args:
      config: The config to bind to the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A new `Runnable` with the config bound.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}
##### `with_fallbacks(self, fallbacks: 'Sequence[Runnable[Input, Output]]', *, exceptions_to_handle: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), exception_key: 'str | None' = None) -> 'RunnableWithFallbacksT[Input, Output]'`
  Add fallbacks to a `Runnable`, returning a new `Runnable`.
  
  The new `Runnable` will try the original `Runnable`, and then each fallback
  in order, upon failures.
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
  
  Example:
      ```python
      from typing import Iterator
  
      from langchain_core.runnables import RunnableGenerator
  
  
      def _generate_immediate_error(input: Iterator) -> Iterator[str]:
          raise ValueError()
          yield ""
  
  
      def _generate(input: Iterator) -> Iterator[str]:
          yield from "foo bar"
  
  
      runnable = RunnableGenerator(_generate_immediate_error).with_fallbacks(
          [RunnableGenerator(_generate)]
      )
      print("".join(runnable.stream({})))  # foo bar
      ```
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
##### `with_listeners(self, *, on_start: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_end: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_error: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None) -> 'Runnable[Input, Output]'`
  Bind lifecycle listeners to a `Runnable`, returning a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called before the `Runnable` starts running, with the `Run`
          object.
      on_end: Called after the `Runnable` finishes running, with the `Run`
          object.
      on_error: Called if the `Runnable` throws an error, with the `Run`
          object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
      from langchain_core.tracers.schemas import Run
  
      import time
  
  
      def test_runnable(time_to_sleep: int):
          time.sleep(time_to_sleep)
  
  
      def fn_start(run_obj: Run):
          print("start_time:", run_obj.start_time)
  
  
      def fn_end(run_obj: Run):
          print("end_time:", run_obj.end_time)
  
  
      chain = RunnableLambda(test_runnable).with_listeners(
          on_start=fn_start, on_end=fn_end
      )
      chain.invoke(2)
      ```
##### `with_retry(self, *, retry_if_exception_type: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), wait_exponential_jitter: 'bool' = True, exponential_jitter_params: 'ExponentialJitterParams | None' = None, stop_after_attempt: 'int' = 3) -> 'Runnable[Input, Output]'`
  Create a new `Runnable` that retries the original `Runnable` on exceptions.
  
  Args:
      retry_if_exception_type: A tuple of exception types to retry on.
      wait_exponential_jitter: Whether to add jitter to the wait
          time between retries.
      stop_after_attempt: The maximum number of attempts to make before
          giving up.
      exponential_jitter_params: Parameters for
          `tenacity.wait_exponential_jitter`. Namely: `initial`, `max`,
          `exp_base`, and `jitter` (all `float` values).
  
  Returns:
      A new `Runnable` that retries the original `Runnable` on exceptions.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
      count = 0
  
  
      def _lambda(x: int) -> None:
          global count
          count = count + 1
          if x == 1:
              raise ValueError("x is 1")
          else:
              pass
  
  
      runnable = RunnableLambda(_lambda)
      try:
          runnable.with_retry(
              stop_after_attempt=2,
              retry_if_exception_type=(ValueError,),
          ).invoke(1)
      except ValueError:
          pass
  
      assert count == 2
      ```
##### `with_types(self, *, input_type: 'type[Input] | None' = None, output_type: 'type[Output] | None' = None) -> 'Runnable[Input, Output]'`
  Bind input and output types to a `Runnable`, returning a new `Runnable`.
  
  Args:
      input_type: The input type to bind to the `Runnable`.
      output_type: The output type to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the types bound.
*类型提示*: {'input_type': 'type[-Input] | None', 'output_type': 'type[+Output] | None', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}


## 类
###### 类: `InjectedState`(InjectedToolArg)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  Annotation for injecting graph state into tool arguments.
  
  This annotation enables tools to access graph state without exposing state
  management details to the language model. Tools annotated with `InjectedState`
  receive state data automatically during execution while remaining invisible
  to the model's tool-calling interface.
  
  Args:
      field: Optional key to extract from the state dictionary. If `None`, the entire
          state is injected. If specified, only that field's value is injected.
          This allows tools to request specific state components rather than
          processing the full state structure.
  
  Example:
      ```python
      from typing import List
      from typing_extensions import Annotated, TypedDict
  
      from langchain_core.messages import BaseMessage, AIMessage
      from langchain.tools import InjectedState, ToolNode, tool
  
  
      class AgentState(TypedDict):
          messages: List[BaseMessage]
          foo: str
  
  
      @tool
      def state_tool(x: int, state: Annotated[dict, InjectedState]) -> str:
          '''Do something with state.'''
          if len(state["messages"]) > 2:
              return state["foo"] + str(x)
          else:
              return "not enough messages"
  
  
      @tool
      def foo_tool(x: int, foo: Annotated[str, InjectedState("foo")]) -> str:
          '''Do something else with state.'''
          return foo + str(x + 1)
  
  
      node = ToolNode([state_tool, foo_tool])
  
      tool_call1 = {"name": "state_tool", "args": {"x": 1}, "id": "1", "type": "tool_call"}
      tool_call2 = {"name": "foo_tool", "args": {"x": 1}, "id": "2", "type": "tool_call"}
      state = {
          "messages": [AIMessage("", tool_calls=[tool_call1, tool_call2])],
          "foo": "bar",
      }
      node.invoke(state)
      ```
  
      ```python
      [
          ToolMessage(content="not enough messages", name="state_tool", tool_call_id="1"),
          ToolMessage(content="bar2", name="foo_tool", tool_call_id="2"),
      ]
      ```
  
  !!! note
      - `InjectedState` arguments are automatically excluded from tool schemas
          presented to language models
      - `ToolNode` handles the injection process during execution
      - Tools can mix regular arguments (controlled by the model) with injected
          arguments (controlled by the system)
      - State injection occurs after the model generates tool calls but before
          tool execution

###### 类: `InjectedStore`(InjectedToolArg)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  Annotation for injecting persistent store into tool arguments.
  
  This annotation enables tools to access LangGraph's persistent storage system
  without exposing storage details to the language model. Tools annotated with
  `InjectedStore` receive the store instance automatically during execution while
  remaining invisible to the model's tool-calling interface.
  
  The store provides persistent, cross-session data storage that tools can use
  for maintaining context, user preferences, or any other data that needs to
  persist beyond individual workflow executions.
  
  !!! warning
      `InjectedStore` annotation requires `langchain-core >= 0.3.8`
  
  Example:
      ```python
      from typing_extensions import Annotated
      from langgraph.store.memory import InMemoryStore
      from langchain.tools import InjectedStore, ToolNode, tool
  
      @tool
      def save_preference(
          key: str,
          value: str,
          store: Annotated[Any, InjectedStore()]
      ) -> str:
          """Save user preference to persistent storage."""
          store.put(("preferences",), key, value)
          return f"Saved {key} = {value}"
  
      @tool
      def get_preference(
          key: str,
          store: Annotated[Any, InjectedStore()]
      ) -> str:
          """Retrieve user preference from persistent storage."""
          result = store.get(("preferences",), key)
          return result.value if result else "Not found"
      ```
  
      Usage with `ToolNode` and graph compilation:
  
      ```python
      from langgraph.graph import StateGraph
      from langgraph.store.memory import InMemoryStore
  
      store = InMemoryStore()
      tool_node = ToolNode([save_preference, get_preference])
  
      graph = StateGraph(State)
      graph.add_node("tools", tool_node)
      compiled_graph = graph.compile(store=store)  # Store is injected automatically
      ```
  
      Cross-session persistence:
  
      ```python
      # First session
      result1 = graph.invoke({"messages": [HumanMessage("Save my favorite color as blue")]})
  
      # Later session - data persists
      result2 = graph.invoke({"messages": [HumanMessage("What's my favorite color?")]})
      ```
  
  !!! note
      - `InjectedStore` arguments are automatically excluded from tool schemas
          presented to language models
      - The store instance is automatically injected by `ToolNode` during execution
      - Tools can access namespaced storage using the store's get/put methods
      - Store injection requires the graph to be compiled with a store instance
      - Multiple tools can share the same store instance for data consistency

###### 类: `ToolNode`(RunnableCallable)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  A node for executing tools in LangGraph workflows.
  
  Handles tool execution patterns including function calls, state injection,
  persistent storage, and control flow. Manages parallel execution,
  error handling.
  
  Use `ToolNode` when building custom workflows that require fine-grained control over
  tool execution—for example, custom routing logic, specialized error handling, or
  non-standard agent architectures.
  
  For standard ReAct-style agents, use [`create_agent`][langchain.agents.create_agent]
  instead. It uses `ToolNode` internally with sensible defaults for the agent loop,
  conditional routing, and error handling.
  
  Input Formats:
      1. **Graph state** with `messages` key that has a list of messages:
          - Common representation for agentic workflows
          - Supports custom messages key via `messages_key` parameter
  
      2. **Message List**: `[AIMessage(..., tool_calls=[...])]`
          - List of messages with tool calls in the last AIMessage
  
      3. **Direct Tool Calls**: `[{"name": "tool", "args": {...}, "id": "1", "type": "tool_call"}]`
          - Bypasses message parsing for direct tool execution
          - For programmatic tool invocation and testing
  
  Output Formats:
      Output format depends on input type and tool behavior:
  
      **For Regular tools**:
  
      - Dict input → `{"messages": [ToolMessage(...)]}`
      - List input → `[ToolMessage(...)]`
  
      **For Command tools**:
  
      - Returns `[Command(...)]` or mixed list with regular tool outputs
      - `Command` can update state, trigger navigation, or send messages
  
  Args:
      tools: A sequence of tools that can be invoked by this node.
  
          Supports:
  
          - **BaseTool instances**: Tools with schemas and metadata
          - **Plain functions**: Automatically converted to tools with inferred schemas
  
      name: The name identifier for this node in the graph. Used for debugging
          and visualization.
      tags: Optional metadata tags to associate with the node for filtering
          and organization.
      handle_tool_errors: Configuration for error handling during tool execution.
          Supports multiple strategies:
  
          - `True`: Catch all errors and return a `ToolMessage` with the default
              error template containing the exception details.
          - `str`: Catch all errors and return a `ToolMessage` with this custom
              error message string.
          - `type[Exception]`: Only catch exceptions with the specified type and
              return the default error message for it.
          - `tuple[type[Exception], ...]`: Only catch exceptions with the specified
              types and return default error messages for them.
          - `Callable[..., str]`: Catch exceptions matching the callable's signature
              and return the string result of calling it with the exception.
          - `False`: Disable error handling entirely, allowing exceptions to
              propagate.
  
          Defaults to a callable that:
  
          - Catches tool invocation errors (due to invalid arguments provided by the
              model) and returns a descriptive error message
          - Ignores tool execution errors (they will be re-raised)
  
      messages_key: The key in the state dictionary that contains the message list.
          This same key will be used for the output `ToolMessage` objects.
  
          Allows custom state schemas with different message field names.
  
  Examples:
      Basic usage:
  
      ```python
      from langchain.tools import ToolNode
      from langchain_core.tools import tool
  
      @tool
      def calculator(a: int, b: int) -> int:
          """Add two numbers."""
          return a + b
  
      tool_node = ToolNode([calculator])
      ```
  
      State injection:
  
      ```python
      from typing_extensions import Annotated
      from langchain.tools import InjectedState
  
      @tool
      def context_tool(query: str, state: Annotated[dict, InjectedState]) -> str:
          """Some tool that uses state."""
          return f"Query: {query}, Messages: {len(state['messages'])}"
  
      tool_node = ToolNode([context_tool])
      ```
  
      Error handling:
  
      ```python
      def handle_errors(e: ValueError) -> str:
          return "Invalid input provided"
  
  
      tool_node = ToolNode([my_tool], handle_tool_errors=handle_errors)
      ```

**属性**:
- `name`: str

**特性 (Properties)**:
- `InputType` -   Input type.
  
          The type of input this `Runnable` accepts specified as a type annotation.
  
          Raises:
              TypeError: If the input type cannot be inferred.
- `OutputType` -   Output Type.
  
          The type of output this `Runnable` produces specified as a type annotation.
  
          Raises:
              TypeError: If the output type cannot be inferred.
- `config_specs` - List configurable fields for this `Runnable`.
- `input_schema` - The type of input this `Runnable` accepts specified as a Pydantic model.
- `output_schema` -   Output schema.
  
          The type of output this `Runnable` produces specified as a Pydantic model.
- `tools_by_name` - Mapping from tool name to BaseTool instance.

**方法**:
##### `abatch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs `ainvoke` in parallel using `asyncio.gather`.
  
  The default implementation of `batch` works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `abatch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'AsyncIterator[tuple[int, Output | Exception]]'`
  Run `ainvoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A tuple of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `ainvoke(self, input: 'Any', config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Any'`
  Transform a single input into an output.
  
  Args:
      input: The input to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
  
  Returns:
      The output of the `Runnable`.
*类型提示*: {'input': 'typing.Any', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'typing.Any'}
##### `as_tool(self, args_schema: 'type[BaseModel] | None' = None, *, name: 'str | None' = None, description: 'str | None' = None, arg_types: 'dict[str, type] | None' = None) -> 'BaseTool'`
  .. beta::
     This API is in beta and may change in the future.
  
  Create a `BaseTool` from a `Runnable`.
  
  `as_tool` will instantiate a `BaseTool` with a name, description, and
  `args_schema` from a `Runnable`. Where possible, schemas are inferred
  from `runnable.get_input_schema`.
  
  Alternatively (e.g., if the `Runnable` takes a dict as input and the specific
  `dict` keys are not typed), the schema can be specified directly with
  `args_schema`.
  
  You can also pass `arg_types` to just specify the required arguments and their
  types.
  
  Args:
      args_schema: The schema for the tool.
      name: The name of the tool.
      description: The description of the tool.
      arg_types: A dictionary of argument names to types.
  
  Returns:
      A `BaseTool` instance.
  
  !!! example "`TypedDict` input"
  
      ```python
      from typing_extensions import TypedDict
      from langchain_core.runnables import RunnableLambda
  
  
      class Args(TypedDict):
          a: int
          b: list[int]
  
  
      def f(x: Args) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool()
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `args_schema`"
  
      ```python
      from typing import Any
      from pydantic import BaseModel, Field
      from langchain_core.runnables import RunnableLambda
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
      class FSchema(BaseModel):
          """Apply a function to an integer and list of integers."""
  
          a: int = Field(..., description="Integer")
          b: list[int] = Field(..., description="List of ints")
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(FSchema)
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `arg_types`"
  
      ```python
      from typing import Any
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(arg_types={"a": int, "b": list[int]})
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`str` input"
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: str) -> str:
          return x + "a"
  
  
      def g(x: str) -> str:
          return x + "z"
  
  
      runnable = RunnableLambda(f) | g
      as_tool = runnable.as_tool()
      as_tool.invoke("b")
      ```
##### `assign(self, **kwargs: 'Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any] | Mapping[str, Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any]]') -> 'RunnableSerializable[Any, Any]'`
  Assigns new fields to the `dict` output of this `Runnable`.
  
  ```python
  from langchain_core.language_models.fake import FakeStreamingListLLM
  from langchain_core.output_parsers import StrOutputParser
  from langchain_core.prompts import SystemMessagePromptTemplate
  from langchain_core.runnables import Runnable
  from operator import itemgetter
  
  prompt = (
      SystemMessagePromptTemplate.from_template("You are a nice assistant.")
      + "{question}"
  )
  model = FakeStreamingListLLM(responses=["foo-lish"])
  
  chain: Runnable = prompt | model | {"str": StrOutputParser()}
  
  chain_with_assign = chain.assign(hello=itemgetter("str") | model)
  
  print(chain_with_assign.input_schema.model_json_schema())
  # {'title': 'PromptInput', 'type': 'object', 'properties':
  {'question': {'title': 'Question', 'type': 'string'}}}
  print(chain_with_assign.output_schema.model_json_schema())
  # {'title': 'RunnableSequenceOutput', 'type': 'object', 'properties':
  {'str': {'title': 'Str',
  'type': 'string'}, 'hello': {'title': 'Hello', 'type': 'string'}}}
  ```
  
  Args:
      **kwargs: A mapping of keys to `Runnable` or `Runnable`-like objects
          that will be invoked with the entire output dict of this `Runnable`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'kwargs': 'typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any], collections.abc.Mapping[str, typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any]]]]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `astream(self, input: 'Input', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'AsyncIterator[Output]'`
  Default implementation of `astream`, which calls `ainvoke`.
  
  Subclasses must override this method if they support streaming output.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': '-Input', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[+Output]'}
##### `astream_events(self, input: 'Any', config: 'RunnableConfig | None' = None, *, version: "Literal['v1', 'v2']" = 'v2', include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[StreamEvent]'`
  Generate a stream of events.
  
  Use to create an iterator over `StreamEvent` that provide real-time information
  about the progress of the `Runnable`, including `StreamEvent` from intermediate
  results.
  
  A `StreamEvent` is a dictionary with the following schema:
  
  - `event`: Event names are of the format:
      `on_[runnable_type]_(start|stream|end)`.
  - `name`: The name of the `Runnable` that generated the event.
  - `run_id`: Randomly generated ID associated with the given execution of the
      `Runnable` that emitted the event. A child `Runnable` that gets invoked as
      part of the execution of a parent `Runnable` is assigned its own unique ID.
  - `parent_ids`: The IDs of the parent runnables that generated the event. The
      root `Runnable` will have an empty list. The order of the parent IDs is from
      the root to the immediate parent. Only available for v2 version of the API.
      The v1 version of the API will return an empty list.
  - `tags`: The tags of the `Runnable` that generated the event.
  - `metadata`: The metadata of the `Runnable` that generated the event.
  - `data`: The data associated with the event. The contents of this field
      depend on the type of event. See the table below for more details.
  
  Below is a table that illustrates some events that might be emitted by various
  chains. Metadata fields have been omitted from the table for brevity.
  Chain definitions have been included after the table.
  
  !!! note
      This reference table is for the v2 version of the schema.
  
  | event                  | name                 | chunk                               | input                                             | output                                              |
  | ---------------------- | -------------------- | ----------------------------------- | ------------------------------------------------- | --------------------------------------------------- |
  | `on_chat_model_start`  | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   |                                                     |
  | `on_chat_model_stream` | `'[model name]'`     | `AIMessageChunk(content="hello")`   |                                                   |                                                     |
  | `on_chat_model_end`    | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   | `AIMessageChunk(content="hello world")`             |
  | `on_llm_start`         | `'[model name]'`     |                                     | `{'input': 'hello'}`                              |                                                     |
  | `on_llm_stream`        | `'[model name]'`     | `'Hello' `                          |                                                   |                                                     |
  | `on_llm_end`           | `'[model name]'`     |                                     | `'Hello human!'`                                  |                                                     |
  | `on_chain_start`       | `'format_docs'`      |                                     |                                                   |                                                     |
  | `on_chain_stream`      | `'format_docs'`      | `'hello world!, goodbye world!'`    |                                                   |                                                     |
  | `on_chain_end`         | `'format_docs'`      |                                     | `[Document(...)]`                                 | `'hello world!, goodbye world!'`                    |
  | `on_tool_start`        | `'some_tool'`        |                                     | `{"x": 1, "y": "2"}`                              |                                                     |
  | `on_tool_end`          | `'some_tool'`        |                                     |                                                   | `{"x": 1, "y": "2"}`                                |
  | `on_retriever_start`   | `'[retriever name]'` |                                     | `{"query": "hello"}`                              |                                                     |
  | `on_retriever_end`     | `'[retriever name]'` |                                     | `{"query": "hello"}`                              | `[Document(...), ..]`                               |
  | `on_prompt_start`      | `'[template_name]'`  |                                     | `{"question": "hello"}`                           |                                                     |
  | `on_prompt_end`        | `'[template_name]'`  |                                     | `{"question": "hello"}`                           | `ChatPromptValue(messages: [SystemMessage, ...])`   |
  
  In addition to the standard events, users can also dispatch custom events (see example below).
  
  Custom events will be only be surfaced with in the v2 version of the API!
  
  A custom event has following format:
  
  | Attribute   | Type   | Description                                                                                               |
  | ----------- | ------ | --------------------------------------------------------------------------------------------------------- |
  | `name`      | `str`  | A user defined name for the event.                                                                        |
  | `data`      | `Any`  | The data associated with the event. This can be anything, though we suggest making it JSON serializable.  |
  
  Here are declarations associated with the standard events shown above:
  
  `format_docs`:
  
  ```python
  def format_docs(docs: list[Document]) -> str:
      '''Format the docs.'''
      return ", ".join([doc.page_content for doc in docs])
  
  
  format_docs = RunnableLambda(format_docs)
  ```
  
  `some_tool`:
  
  ```python
  @tool
  def some_tool(x: int, y: str) -> dict:
      '''Some_tool.'''
      return {"x": x, "y": y}
  ```
  
  `prompt`:
  
  ```python
  template = ChatPromptTemplate.from_messages(
      [
          ("system", "You are Cat Agent 007"),
          ("human", "{question}"),
      ]
  ).with_config({"run_name": "my_template", "tags": ["my_template"]})
  ```
  
  !!! example
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      async def reverse(s: str) -> str:
          return s[::-1]
  
  
      chain = RunnableLambda(func=reverse)
  
      events = [
          event async for event in chain.astream_events("hello", version="v2")
      ]
  
      # Will produce the following events
      # (run_id, and parent_ids has been omitted for brevity):
      [
          {
              "data": {"input": "hello"},
              "event": "on_chain_start",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"chunk": "olleh"},
              "event": "on_chain_stream",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"output": "olleh"},
              "event": "on_chain_end",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
      ]
      ```
  
  ```python title="Dispatch custom event"
  from langchain_core.callbacks.manager import (
      adispatch_custom_event,
  )
  from langchain_core.runnables import RunnableLambda, RunnableConfig
  import asyncio
  
  
  async def slow_thing(some_input: str, config: RunnableConfig) -> str:
      """Do something that takes a long time."""
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 1 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 2 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      return "Done"
  
  slow_thing = RunnableLambda(slow_thing)
  
  async for event in slow_thing.astream_events("some_input", version="v2"):
      print(event)
  ```
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      version: The version of the schema to use, either `'v2'` or `'v1'`.
  
          Users should use `'v2'`.
  
          `'v1'` is for backwards compatibility and will be deprecated
          in `0.4.0`.
  
          No default will be assigned until the API is stabilized.
          custom events will only be surfaced in `'v2'`.
      include_names: Only include events from `Runnable` objects with matching names.
      include_types: Only include events from `Runnable` objects with matching types.
      include_tags: Only include events from `Runnable` objects with matching tags.
      exclude_names: Exclude events from `Runnable` objects with matching names.
      exclude_types: Exclude events from `Runnable` objects with matching types.
      exclude_tags: Exclude events from `Runnable` objects with matching tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
          These will be passed to `astream_log` as this implementation
          of `astream_events` is built on top of `astream_log`.
  
  Yields:
      An async stream of `StreamEvent`.
  
  Raises:
      NotImplementedError: If the version is not `'v1'` or `'v2'`.
##### `astream_log(self, input: 'Any', config: 'RunnableConfig | None' = None, *, diff: 'bool' = True, with_streamed_output_list: 'bool' = True, include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[RunLogPatch] | AsyncIterator[RunLog]'`
  Stream all output from a `Runnable`, as reported to the callback system.
  
  This includes all inner runs of LLMs, Retrievers, Tools, etc.
  
  Output is streamed as Log objects, which include a list of
  Jsonpatch ops that describe how the state of the run has changed in each
  step, and the final state of the run.
  
  The Jsonpatch ops can be applied in order to construct state.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      diff: Whether to yield diffs between each step or the current state.
      with_streamed_output_list: Whether to yield the `streamed_output` list.
      include_names: Only include logs with these names.
      include_types: Only include logs with these types.
      include_tags: Only include logs with these tags.
      exclude_names: Exclude logs with these names.
      exclude_types: Exclude logs with these types.
      exclude_tags: Exclude logs with these tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A `RunLogPatch` or `RunLog` object.
##### `atransform(self, input: 'AsyncIterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'AsyncIterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of atransform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An async iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.AsyncIterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[+Output]'}
##### `batch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs invoke in parallel using a thread pool executor.
  
  The default implementation of batch works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`. The config supports
          standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work
          to do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `batch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'Iterator[tuple[int, Output | Exception]]'`
  Run `invoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      Tuples of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `bind(self, **kwargs: 'Any') -> 'Runnable[Input, Output]'`
  Bind arguments to a `Runnable`, returning a new `Runnable`.
  
  Useful when a `Runnable` in a chain requires an argument that is not
  in the output of the previous `Runnable` or included in the user input.
  
  Args:
      **kwargs: The arguments to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the arguments bound.
  
  Example:
      ```python
      from langchain_ollama import ChatOllama
      from langchain_core.output_parsers import StrOutputParser
  
      model = ChatOllama(model="llama3.1")
  
      # Without bind
      chain = model | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two three four five.'
  
      # With bind
      chain = model.bind(stop=["three"]) | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two'
      ```
*类型提示*: {'kwargs': 'typing.Any', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}
##### `config_schema(self, *, include: 'Sequence[str] | None' = None) -> 'type[BaseModel]'`
  The type of config this `Runnable` accepts specified as a Pydantic model.
  
  To mark a field as configurable, see the `configurable_fields`
  and `configurable_alternatives` methods.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A Pydantic model that can be used to validate config.
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_config_jsonschema(self, *, include: 'Sequence[str] | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the config of the `Runnable`.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A JSON schema that represents the config of the `Runnable`.
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'dict[str, typing.Any]'}
##### `get_graph(self, config: 'RunnableConfig | None' = None) -> 'Graph'`
Return a graph representation of this `Runnable`.
##### `get_input_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the input to the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the input to the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_input_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_input_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate input to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic input schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an input schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate input.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_name(self, suffix: 'str | None' = None, *, name: 'str | None' = None) -> 'str'`
  Get the name of the `Runnable`.
  
  Args:
      suffix: An optional suffix to append to the name.
      name: An optional name to use instead of the `Runnable`'s name.
  
  Returns:
      The name of the `Runnable`.
*类型提示*: {'suffix': 'str | None', 'name': 'str | None', 'return': "<class 'str'>"}
##### `get_output_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the output of the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the output of the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_output_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_output_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate output to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic output schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an output schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate output.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_prompts(self, config: 'RunnableConfig | None' = None) -> 'list[BasePromptTemplate]'`
Return a list of prompts used by this `Runnable`.
##### `invoke(self, input: 'Any', config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Any'`
  Transform a single input into an output.
  
  Args:
      input: The input to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
  
  Returns:
      The output of the `Runnable`.
*类型提示*: {'input': 'typing.Any', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'typing.Any'}
##### `map(self) -> 'Runnable[list[Input], list[Output]]'`
  Return a new `Runnable` that maps a list of inputs to a list of outputs.
  
  Calls `invoke` with each input.
  
  Returns:
      A new `Runnable` that maps a list of inputs to a list of outputs.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def _lambda(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(_lambda)
      print(runnable.map().invoke([1, 2, 3]))  # [2, 3, 4]
      ```
*类型提示*: {'return': 'langchain_core.runnables.base.Runnable[list[-Input], list[+Output]]'}
##### `pick(self, keys: 'str | list[str]') -> 'RunnableSerializable[Any, Any]'`
  Pick keys from the output `dict` of this `Runnable`.
  
  !!! example "Pick a single key"
  
      ```python
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
      chain = RunnableMap(str=as_str, json=as_json)
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3]}
  
      json_only_chain = chain.pick("json")
      json_only_chain.invoke("[1, 2, 3]")
      # -> [1, 2, 3]
      ```
  
  !!! example "Pick a list of keys"
  
      ```python
      from typing import Any
  
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
  
  
      def as_bytes(x: Any) -> bytes:
          return bytes(x, "utf-8")
  
  
      chain = RunnableMap(
          str=as_str, json=as_json, bytes=RunnableLambda(as_bytes)
      )
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
  
      json_and_bytes_chain = chain.pick(["json", "bytes"])
      json_and_bytes_chain.invoke("[1, 2, 3]")
      # -> {"json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
      ```
  
  Args:
      keys: A key or list of keys to pick from the output dict.
  
  Returns:
      a new `Runnable`.
*类型提示*: {'keys': 'str | list[str]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `pipe(self, *others: 'Runnable[Any, Other] | Callable[[Any], Other]', name: 'str | None' = None) -> 'RunnableSerializable[Input, Other]'`
  Pipe `Runnable` objects.
  
  Compose this `Runnable` with `Runnable`-like objects to make a
  `RunnableSequence`.
  
  Equivalent to `RunnableSequence(self, *others)` or `self | others[0] | ...`
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      def mul_two(x: int) -> int:
          return x * 2
  
  
      runnable_1 = RunnableLambda(add_one)
      runnable_2 = RunnableLambda(mul_two)
      sequence = runnable_1.pipe(runnable_2)
      # Or equivalently:
      # sequence = runnable_1 | runnable_2
      # sequence = RunnableSequence(first=runnable_1, last=runnable_2)
      sequence.invoke(1)
      await sequence.ainvoke(1)
      # -> 4
  
      sequence.batch([1, 2, 3])
      await sequence.abatch([1, 2, 3])
      # -> [4, 6, 8]
      ```
  
  Args:
      *others: Other `Runnable` or `Runnable`-like objects to compose
      name: An optional name for the resulting `RunnableSequence`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'others': 'typing.Union[langchain_core.runnables.base.Runnable[typing.Any, ~Other], collections.abc.Callable[[typing.Any], ~Other]]', 'name': 'str | None', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[TypeVar, TypeVar]'>"}
##### `stream(self, input: 'Input', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'Iterator[Output]'`
  Default implementation of `stream`, which calls `invoke`.
  
  Subclasses must override this method if they support streaming output.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': '-Input', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[+Output]'}
##### `transform(self, input: 'Iterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'Iterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of transform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.Iterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[+Output]'}
##### `with_alisteners(self, *, on_start: 'AsyncListener | None' = None, on_end: 'AsyncListener | None' = None, on_error: 'AsyncListener | None' = None) -> 'Runnable[Input, Output]'`
  Bind async lifecycle listeners to a `Runnable`.
  
  Returns a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called asynchronously before the `Runnable` starts running,
          with the `Run` object.
      on_end: Called asynchronously after the `Runnable` finishes running,
          with the `Run` object.
      on_error: Called asynchronously if the `Runnable` throws an error,
          with the `Run` object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda, Runnable
      from datetime import datetime, timezone
      import time
      import asyncio
  
  
      def format_t(timestamp: float) -> str:
          return datetime.fromtimestamp(timestamp, tz=timezone.utc).isoformat()
  
  
      async def test_runnable(time_to_sleep: int):
          print(f"Runnable[{time_to_sleep}s]: starts at {format_t(time.time())}")
          await asyncio.sleep(time_to_sleep)
          print(f"Runnable[{time_to_sleep}s]: ends at {format_t(time.time())}")
  
  
      async def fn_start(run_obj: Runnable):
          print(f"on start callback starts at {format_t(time.time())}")
          await asyncio.sleep(3)
          print(f"on start callback ends at {format_t(time.time())}")
  
  
      async def fn_end(run_obj: Runnable):
          print(f"on end callback starts at {format_t(time.time())}")
          await asyncio.sleep(2)
          print(f"on end callback ends at {format_t(time.time())}")
  
  
      runnable = RunnableLambda(test_runnable).with_alisteners(
          on_start=fn_start, on_end=fn_end
      )
  
  
      async def concurrent_runs():
          await asyncio.gather(runnable.ainvoke(2), runnable.ainvoke(3))
  
  
      asyncio.run(concurrent_runs())
      # Result:
      # on start callback starts at 2025-03-01T07:05:22.875378+00:00
      # on start callback starts at 2025-03-01T07:05:22.875495+00:00
      # on start callback ends at 2025-03-01T07:05:25.878862+00:00
      # on start callback ends at 2025-03-01T07:05:25.878947+00:00
      # Runnable[2s]: starts at 2025-03-01T07:05:25.879392+00:00
      # Runnable[3s]: starts at 2025-03-01T07:05:25.879804+00:00
      # Runnable[2s]: ends at 2025-03-01T07:05:27.881998+00:00
      # on end callback starts at 2025-03-01T07:05:27.882360+00:00
      # Runnable[3s]: ends at 2025-03-01T07:05:28.881737+00:00
      # on end callback starts at 2025-03-01T07:05:28.882428+00:00
      # on end callback ends at 2025-03-01T07:05:29.883893+00:00
      # on end callback ends at 2025-03-01T07:05:30.884831+00:00
      ```
##### `with_config(self, config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Runnable[Input, Output]'`
  Bind config to a `Runnable`, returning a new `Runnable`.
  
  Args:
      config: The config to bind to the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A new `Runnable` with the config bound.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}
##### `with_fallbacks(self, fallbacks: 'Sequence[Runnable[Input, Output]]', *, exceptions_to_handle: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), exception_key: 'str | None' = None) -> 'RunnableWithFallbacksT[Input, Output]'`
  Add fallbacks to a `Runnable`, returning a new `Runnable`.
  
  The new `Runnable` will try the original `Runnable`, and then each fallback
  in order, upon failures.
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
  
  Example:
      ```python
      from typing import Iterator
  
      from langchain_core.runnables import RunnableGenerator
  
  
      def _generate_immediate_error(input: Iterator) -> Iterator[str]:
          raise ValueError()
          yield ""
  
  
      def _generate(input: Iterator) -> Iterator[str]:
          yield from "foo bar"
  
  
      runnable = RunnableGenerator(_generate_immediate_error).with_fallbacks(
          [RunnableGenerator(_generate)]
      )
      print("".join(runnable.stream({})))  # foo bar
      ```
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
##### `with_listeners(self, *, on_start: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_end: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_error: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None) -> 'Runnable[Input, Output]'`
  Bind lifecycle listeners to a `Runnable`, returning a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called before the `Runnable` starts running, with the `Run`
          object.
      on_end: Called after the `Runnable` finishes running, with the `Run`
          object.
      on_error: Called if the `Runnable` throws an error, with the `Run`
          object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
      from langchain_core.tracers.schemas import Run
  
      import time
  
  
      def test_runnable(time_to_sleep: int):
          time.sleep(time_to_sleep)
  
  
      def fn_start(run_obj: Run):
          print("start_time:", run_obj.start_time)
  
  
      def fn_end(run_obj: Run):
          print("end_time:", run_obj.end_time)
  
  
      chain = RunnableLambda(test_runnable).with_listeners(
          on_start=fn_start, on_end=fn_end
      )
      chain.invoke(2)
      ```
##### `with_retry(self, *, retry_if_exception_type: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), wait_exponential_jitter: 'bool' = True, exponential_jitter_params: 'ExponentialJitterParams | None' = None, stop_after_attempt: 'int' = 3) -> 'Runnable[Input, Output]'`
  Create a new `Runnable` that retries the original `Runnable` on exceptions.
  
  Args:
      retry_if_exception_type: A tuple of exception types to retry on.
      wait_exponential_jitter: Whether to add jitter to the wait
          time between retries.
      stop_after_attempt: The maximum number of attempts to make before
          giving up.
      exponential_jitter_params: Parameters for
          `tenacity.wait_exponential_jitter`. Namely: `initial`, `max`,
          `exp_base`, and `jitter` (all `float` values).
  
  Returns:
      A new `Runnable` that retries the original `Runnable` on exceptions.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
      count = 0
  
  
      def _lambda(x: int) -> None:
          global count
          count = count + 1
          if x == 1:
              raise ValueError("x is 1")
          else:
              pass
  
  
      runnable = RunnableLambda(_lambda)
      try:
          runnable.with_retry(
              stop_after_attempt=2,
              retry_if_exception_type=(ValueError,),
          ).invoke(1)
      except ValueError:
          pass
  
      assert count == 2
      ```
##### `with_types(self, *, input_type: 'type[Input] | None' = None, output_type: 'type[Output] | None' = None) -> 'Runnable[Input, Output]'`
  Bind input and output types to a `Runnable`, returning a new `Runnable`.
  
  Args:
      input_type: The input type to bind to the `Runnable`.
      output_type: The output type to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the types bound.
*类型提示*: {'input_type': 'type[-Input] | None', 'output_type': 'type[+Output] | None', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}

###### 类: `ToolRuntime`(Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  Runtime context automatically injected into tools.
  
  When a tool function has a parameter named `tool_runtime` with type hint
  `ToolRuntime`, the tool execution system will automatically inject an instance
  containing:
  
  - `state`: The current graph state
  - `tool_call_id`: The ID of the current tool call
  - `config`: `RunnableConfig` for the current execution
  - `context`: Runtime context (from langgraph `Runtime`)
  - `store`: `BaseStore` instance for persistent storage (from langgraph `Runtime`)
  - `stream_writer`: `StreamWriter` for streaming output (from langgraph `Runtime`)
  
  No `Annotated` wrapper is needed - just use `runtime: ToolRuntime`
  as a parameter.
  
  Example:
      ```python
      from langchain_core.tools import tool
      from langchain.tools import ToolRuntime
  
      @tool
      def my_tool(x: int, runtime: ToolRuntime) -> str:
          """Tool that accesses runtime context."""
          # Access state
          messages = tool_runtime.state["messages"]
  
          # Access tool_call_id
          print(f"Tool call ID: {tool_runtime.tool_call_id}")
  
          # Access config
          print(f"Run ID: {tool_runtime.config.get('run_id')}")
  
          # Access runtime context
          user_id = tool_runtime.context.get("user_id")
  
          # Access store
          tool_runtime.store.put(("metrics",), "count", 1)
  
          # Stream output
          tool_runtime.stream_writer.write("Processing...")
  
          return f"Processed {x}"
      ```
  
  !!! note
      This is a marker class used for type checking and detection.
      The actual runtime object will be constructed during tool execution.

###### 类: `ValidationNode`(RunnableCallable)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_validator.py`

**描述**:
  A node that validates all tools requests from the last `AIMessage`.
  
  It can be used either in `StateGraph` with a `'messages'` key.
  
  !!! note
  
      This node does not actually **run** the tools, it only validates the tool calls,
      which is useful for extraction and other use cases where you need to generate
      structured output that conforms to a complex schema without losing the original
      messages and tool IDs (for use in multi-turn conversations).
  
  Returns:
      (Union[Dict[str, List[ToolMessage]], Sequence[ToolMessage]]): A list of
          `ToolMessage` objects with the validated content or error messages.
  
  Example:
      ```python title="Example usage for re-prompting the model to generate a valid response:"
      from typing import Literal, Annotated
      from typing_extensions import TypedDict
  
      from langchain_anthropic import ChatAnthropic
      from pydantic import BaseModel, field_validator
  
      from langgraph.graph import END, START, StateGraph
      from langgraph.prebuilt import ValidationNode
      from langgraph.graph.message import add_messages
  
      class SelectNumber(BaseModel):
          a: int
  
          @field_validator("a")
          def a_must_be_meaningful(cls, v):
              if v != 37:
                  raise ValueError("Only 37 is allowed")
              return v
  
      builder = StateGraph(Annotated[list, add_messages])
      llm = ChatAnthropic(model="claude-3-5-haiku-latest").bind_tools([SelectNumber])
      builder.add_node("model", llm)
      builder.add_node("validation", ValidationNode([SelectNumber]))
      builder.add_edge(START, "model")
  
      def should_validate(state: list) -> Literal["validation", "__end__"]:
          if state[-1].tool_calls:
              return "validation"
          return END
  
      builder.add_conditional_edges("model", should_validate)
  
      def should_reprompt(state: list) -> Literal["model", "__end__"]:
          for msg in state[::-1]:
              # None of the tool calls were errors
              if msg.type == "ai":
                  return END
              if msg.additional_kwargs.get("is_error"):
                  return "model"
          return END
  
      builder.add_conditional_edges("validation", should_reprompt)
  
      graph = builder.compile()
      res = graph.invoke(("user", "Select a number, any number"))
      # Show the retry logic
      for msg in res:
          msg.pretty_print()
      ```

**特性 (Properties)**:
- `InputType` -   Input type.
  
          The type of input this `Runnable` accepts specified as a type annotation.
  
          Raises:
              TypeError: If the input type cannot be inferred.
- `OutputType` -   Output Type.
  
          The type of output this `Runnable` produces specified as a type annotation.
  
          Raises:
              TypeError: If the output type cannot be inferred.
- `config_specs` - List configurable fields for this `Runnable`.
- `input_schema` - The type of input this `Runnable` accepts specified as a Pydantic model.
- `output_schema` -   Output schema.
  
          The type of output this `Runnable` produces specified as a Pydantic model.

**方法**:
##### `abatch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs `ainvoke` in parallel using `asyncio.gather`.
  
  The default implementation of `batch` works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `abatch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'AsyncIterator[tuple[int, Output | Exception]]'`
  Run `ainvoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A tuple of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `ainvoke(self, input: 'Any', config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Any'`
  Transform a single input into an output.
  
  Args:
      input: The input to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
  
  Returns:
      The output of the `Runnable`.
*类型提示*: {'input': 'typing.Any', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'typing.Any'}
##### `as_tool(self, args_schema: 'type[BaseModel] | None' = None, *, name: 'str | None' = None, description: 'str | None' = None, arg_types: 'dict[str, type] | None' = None) -> 'BaseTool'`
  .. beta::
     This API is in beta and may change in the future.
  
  Create a `BaseTool` from a `Runnable`.
  
  `as_tool` will instantiate a `BaseTool` with a name, description, and
  `args_schema` from a `Runnable`. Where possible, schemas are inferred
  from `runnable.get_input_schema`.
  
  Alternatively (e.g., if the `Runnable` takes a dict as input and the specific
  `dict` keys are not typed), the schema can be specified directly with
  `args_schema`.
  
  You can also pass `arg_types` to just specify the required arguments and their
  types.
  
  Args:
      args_schema: The schema for the tool.
      name: The name of the tool.
      description: The description of the tool.
      arg_types: A dictionary of argument names to types.
  
  Returns:
      A `BaseTool` instance.
  
  !!! example "`TypedDict` input"
  
      ```python
      from typing_extensions import TypedDict
      from langchain_core.runnables import RunnableLambda
  
  
      class Args(TypedDict):
          a: int
          b: list[int]
  
  
      def f(x: Args) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool()
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `args_schema`"
  
      ```python
      from typing import Any
      from pydantic import BaseModel, Field
      from langchain_core.runnables import RunnableLambda
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
      class FSchema(BaseModel):
          """Apply a function to an integer and list of integers."""
  
          a: int = Field(..., description="Integer")
          b: list[int] = Field(..., description="List of ints")
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(FSchema)
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `arg_types`"
  
      ```python
      from typing import Any
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(arg_types={"a": int, "b": list[int]})
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`str` input"
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: str) -> str:
          return x + "a"
  
  
      def g(x: str) -> str:
          return x + "z"
  
  
      runnable = RunnableLambda(f) | g
      as_tool = runnable.as_tool()
      as_tool.invoke("b")
      ```
##### `assign(self, **kwargs: 'Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any] | Mapping[str, Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any]]') -> 'RunnableSerializable[Any, Any]'`
  Assigns new fields to the `dict` output of this `Runnable`.
  
  ```python
  from langchain_core.language_models.fake import FakeStreamingListLLM
  from langchain_core.output_parsers import StrOutputParser
  from langchain_core.prompts import SystemMessagePromptTemplate
  from langchain_core.runnables import Runnable
  from operator import itemgetter
  
  prompt = (
      SystemMessagePromptTemplate.from_template("You are a nice assistant.")
      + "{question}"
  )
  model = FakeStreamingListLLM(responses=["foo-lish"])
  
  chain: Runnable = prompt | model | {"str": StrOutputParser()}
  
  chain_with_assign = chain.assign(hello=itemgetter("str") | model)
  
  print(chain_with_assign.input_schema.model_json_schema())
  # {'title': 'PromptInput', 'type': 'object', 'properties':
  {'question': {'title': 'Question', 'type': 'string'}}}
  print(chain_with_assign.output_schema.model_json_schema())
  # {'title': 'RunnableSequenceOutput', 'type': 'object', 'properties':
  {'str': {'title': 'Str',
  'type': 'string'}, 'hello': {'title': 'Hello', 'type': 'string'}}}
  ```
  
  Args:
      **kwargs: A mapping of keys to `Runnable` or `Runnable`-like objects
          that will be invoked with the entire output dict of this `Runnable`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'kwargs': 'typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any], collections.abc.Mapping[str, typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any]]]]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `astream(self, input: 'Input', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'AsyncIterator[Output]'`
  Default implementation of `astream`, which calls `ainvoke`.
  
  Subclasses must override this method if they support streaming output.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': '-Input', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[+Output]'}
##### `astream_events(self, input: 'Any', config: 'RunnableConfig | None' = None, *, version: "Literal['v1', 'v2']" = 'v2', include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[StreamEvent]'`
  Generate a stream of events.
  
  Use to create an iterator over `StreamEvent` that provide real-time information
  about the progress of the `Runnable`, including `StreamEvent` from intermediate
  results.
  
  A `StreamEvent` is a dictionary with the following schema:
  
  - `event`: Event names are of the format:
      `on_[runnable_type]_(start|stream|end)`.
  - `name`: The name of the `Runnable` that generated the event.
  - `run_id`: Randomly generated ID associated with the given execution of the
      `Runnable` that emitted the event. A child `Runnable` that gets invoked as
      part of the execution of a parent `Runnable` is assigned its own unique ID.
  - `parent_ids`: The IDs of the parent runnables that generated the event. The
      root `Runnable` will have an empty list. The order of the parent IDs is from
      the root to the immediate parent. Only available for v2 version of the API.
      The v1 version of the API will return an empty list.
  - `tags`: The tags of the `Runnable` that generated the event.
  - `metadata`: The metadata of the `Runnable` that generated the event.
  - `data`: The data associated with the event. The contents of this field
      depend on the type of event. See the table below for more details.
  
  Below is a table that illustrates some events that might be emitted by various
  chains. Metadata fields have been omitted from the table for brevity.
  Chain definitions have been included after the table.
  
  !!! note
      This reference table is for the v2 version of the schema.
  
  | event                  | name                 | chunk                               | input                                             | output                                              |
  | ---------------------- | -------------------- | ----------------------------------- | ------------------------------------------------- | --------------------------------------------------- |
  | `on_chat_model_start`  | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   |                                                     |
  | `on_chat_model_stream` | `'[model name]'`     | `AIMessageChunk(content="hello")`   |                                                   |                                                     |
  | `on_chat_model_end`    | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   | `AIMessageChunk(content="hello world")`             |
  | `on_llm_start`         | `'[model name]'`     |                                     | `{'input': 'hello'}`                              |                                                     |
  | `on_llm_stream`        | `'[model name]'`     | `'Hello' `                          |                                                   |                                                     |
  | `on_llm_end`           | `'[model name]'`     |                                     | `'Hello human!'`                                  |                                                     |
  | `on_chain_start`       | `'format_docs'`      |                                     |                                                   |                                                     |
  | `on_chain_stream`      | `'format_docs'`      | `'hello world!, goodbye world!'`    |                                                   |                                                     |
  | `on_chain_end`         | `'format_docs'`      |                                     | `[Document(...)]`                                 | `'hello world!, goodbye world!'`                    |
  | `on_tool_start`        | `'some_tool'`        |                                     | `{"x": 1, "y": "2"}`                              |                                                     |
  | `on_tool_end`          | `'some_tool'`        |                                     |                                                   | `{"x": 1, "y": "2"}`                                |
  | `on_retriever_start`   | `'[retriever name]'` |                                     | `{"query": "hello"}`                              |                                                     |
  | `on_retriever_end`     | `'[retriever name]'` |                                     | `{"query": "hello"}`                              | `[Document(...), ..]`                               |
  | `on_prompt_start`      | `'[template_name]'`  |                                     | `{"question": "hello"}`                           |                                                     |
  | `on_prompt_end`        | `'[template_name]'`  |                                     | `{"question": "hello"}`                           | `ChatPromptValue(messages: [SystemMessage, ...])`   |
  
  In addition to the standard events, users can also dispatch custom events (see example below).
  
  Custom events will be only be surfaced with in the v2 version of the API!
  
  A custom event has following format:
  
  | Attribute   | Type   | Description                                                                                               |
  | ----------- | ------ | --------------------------------------------------------------------------------------------------------- |
  | `name`      | `str`  | A user defined name for the event.                                                                        |
  | `data`      | `Any`  | The data associated with the event. This can be anything, though we suggest making it JSON serializable.  |
  
  Here are declarations associated with the standard events shown above:
  
  `format_docs`:
  
  ```python
  def format_docs(docs: list[Document]) -> str:
      '''Format the docs.'''
      return ", ".join([doc.page_content for doc in docs])
  
  
  format_docs = RunnableLambda(format_docs)
  ```
  
  `some_tool`:
  
  ```python
  @tool
  def some_tool(x: int, y: str) -> dict:
      '''Some_tool.'''
      return {"x": x, "y": y}
  ```
  
  `prompt`:
  
  ```python
  template = ChatPromptTemplate.from_messages(
      [
          ("system", "You are Cat Agent 007"),
          ("human", "{question}"),
      ]
  ).with_config({"run_name": "my_template", "tags": ["my_template"]})
  ```
  
  !!! example
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      async def reverse(s: str) -> str:
          return s[::-1]
  
  
      chain = RunnableLambda(func=reverse)
  
      events = [
          event async for event in chain.astream_events("hello", version="v2")
      ]
  
      # Will produce the following events
      # (run_id, and parent_ids has been omitted for brevity):
      [
          {
              "data": {"input": "hello"},
              "event": "on_chain_start",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"chunk": "olleh"},
              "event": "on_chain_stream",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"output": "olleh"},
              "event": "on_chain_end",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
      ]
      ```
  
  ```python title="Dispatch custom event"
  from langchain_core.callbacks.manager import (
      adispatch_custom_event,
  )
  from langchain_core.runnables import RunnableLambda, RunnableConfig
  import asyncio
  
  
  async def slow_thing(some_input: str, config: RunnableConfig) -> str:
      """Do something that takes a long time."""
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 1 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 2 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      return "Done"
  
  slow_thing = RunnableLambda(slow_thing)
  
  async for event in slow_thing.astream_events("some_input", version="v2"):
      print(event)
  ```
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      version: The version of the schema to use, either `'v2'` or `'v1'`.
  
          Users should use `'v2'`.
  
          `'v1'` is for backwards compatibility and will be deprecated
          in `0.4.0`.
  
          No default will be assigned until the API is stabilized.
          custom events will only be surfaced in `'v2'`.
      include_names: Only include events from `Runnable` objects with matching names.
      include_types: Only include events from `Runnable` objects with matching types.
      include_tags: Only include events from `Runnable` objects with matching tags.
      exclude_names: Exclude events from `Runnable` objects with matching names.
      exclude_types: Exclude events from `Runnable` objects with matching types.
      exclude_tags: Exclude events from `Runnable` objects with matching tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
          These will be passed to `astream_log` as this implementation
          of `astream_events` is built on top of `astream_log`.
  
  Yields:
      An async stream of `StreamEvent`.
  
  Raises:
      NotImplementedError: If the version is not `'v1'` or `'v2'`.
##### `astream_log(self, input: 'Any', config: 'RunnableConfig | None' = None, *, diff: 'bool' = True, with_streamed_output_list: 'bool' = True, include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[RunLogPatch] | AsyncIterator[RunLog]'`
  Stream all output from a `Runnable`, as reported to the callback system.
  
  This includes all inner runs of LLMs, Retrievers, Tools, etc.
  
  Output is streamed as Log objects, which include a list of
  Jsonpatch ops that describe how the state of the run has changed in each
  step, and the final state of the run.
  
  The Jsonpatch ops can be applied in order to construct state.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      diff: Whether to yield diffs between each step or the current state.
      with_streamed_output_list: Whether to yield the `streamed_output` list.
      include_names: Only include logs with these names.
      include_types: Only include logs with these types.
      include_tags: Only include logs with these tags.
      exclude_names: Exclude logs with these names.
      exclude_types: Exclude logs with these types.
      exclude_tags: Exclude logs with these tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A `RunLogPatch` or `RunLog` object.
##### `atransform(self, input: 'AsyncIterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'AsyncIterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of atransform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An async iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.AsyncIterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[+Output]'}
##### `batch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs invoke in parallel using a thread pool executor.
  
  The default implementation of batch works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`. The config supports
          standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work
          to do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `batch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'Iterator[tuple[int, Output | Exception]]'`
  Run `invoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      Tuples of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `bind(self, **kwargs: 'Any') -> 'Runnable[Input, Output]'`
  Bind arguments to a `Runnable`, returning a new `Runnable`.
  
  Useful when a `Runnable` in a chain requires an argument that is not
  in the output of the previous `Runnable` or included in the user input.
  
  Args:
      **kwargs: The arguments to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the arguments bound.
  
  Example:
      ```python
      from langchain_ollama import ChatOllama
      from langchain_core.output_parsers import StrOutputParser
  
      model = ChatOllama(model="llama3.1")
  
      # Without bind
      chain = model | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two three four five.'
  
      # With bind
      chain = model.bind(stop=["three"]) | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two'
      ```
*类型提示*: {'kwargs': 'typing.Any', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}
##### `config_schema(self, *, include: 'Sequence[str] | None' = None) -> 'type[BaseModel]'`
  The type of config this `Runnable` accepts specified as a Pydantic model.
  
  To mark a field as configurable, see the `configurable_fields`
  and `configurable_alternatives` methods.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A Pydantic model that can be used to validate config.
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_config_jsonschema(self, *, include: 'Sequence[str] | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the config of the `Runnable`.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A JSON schema that represents the config of the `Runnable`.
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'dict[str, typing.Any]'}
##### `get_graph(self, config: 'RunnableConfig | None' = None) -> 'Graph'`
Return a graph representation of this `Runnable`.
##### `get_input_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the input to the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the input to the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_input_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_input_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate input to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic input schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an input schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate input.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_name(self, suffix: 'str | None' = None, *, name: 'str | None' = None) -> 'str'`
  Get the name of the `Runnable`.
  
  Args:
      suffix: An optional suffix to append to the name.
      name: An optional name to use instead of the `Runnable`'s name.
  
  Returns:
      The name of the `Runnable`.
*类型提示*: {'suffix': 'str | None', 'name': 'str | None', 'return': "<class 'str'>"}
##### `get_output_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the output of the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the output of the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_output_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_output_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate output to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic output schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an output schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate output.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_prompts(self, config: 'RunnableConfig | None' = None) -> 'list[BasePromptTemplate]'`
Return a list of prompts used by this `Runnable`.
##### `invoke(self, input: 'Any', config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Any'`
  Transform a single input into an output.
  
  Args:
      input: The input to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
  
  Returns:
      The output of the `Runnable`.
*类型提示*: {'input': 'typing.Any', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'typing.Any'}
##### `map(self) -> 'Runnable[list[Input], list[Output]]'`
  Return a new `Runnable` that maps a list of inputs to a list of outputs.
  
  Calls `invoke` with each input.
  
  Returns:
      A new `Runnable` that maps a list of inputs to a list of outputs.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def _lambda(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(_lambda)
      print(runnable.map().invoke([1, 2, 3]))  # [2, 3, 4]
      ```
*类型提示*: {'return': 'langchain_core.runnables.base.Runnable[list[-Input], list[+Output]]'}
##### `pick(self, keys: 'str | list[str]') -> 'RunnableSerializable[Any, Any]'`
  Pick keys from the output `dict` of this `Runnable`.
  
  !!! example "Pick a single key"
  
      ```python
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
      chain = RunnableMap(str=as_str, json=as_json)
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3]}
  
      json_only_chain = chain.pick("json")
      json_only_chain.invoke("[1, 2, 3]")
      # -> [1, 2, 3]
      ```
  
  !!! example "Pick a list of keys"
  
      ```python
      from typing import Any
  
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
  
  
      def as_bytes(x: Any) -> bytes:
          return bytes(x, "utf-8")
  
  
      chain = RunnableMap(
          str=as_str, json=as_json, bytes=RunnableLambda(as_bytes)
      )
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
  
      json_and_bytes_chain = chain.pick(["json", "bytes"])
      json_and_bytes_chain.invoke("[1, 2, 3]")
      # -> {"json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
      ```
  
  Args:
      keys: A key or list of keys to pick from the output dict.
  
  Returns:
      a new `Runnable`.
*类型提示*: {'keys': 'str | list[str]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `pipe(self, *others: 'Runnable[Any, Other] | Callable[[Any], Other]', name: 'str | None' = None) -> 'RunnableSerializable[Input, Other]'`
  Pipe `Runnable` objects.
  
  Compose this `Runnable` with `Runnable`-like objects to make a
  `RunnableSequence`.
  
  Equivalent to `RunnableSequence(self, *others)` or `self | others[0] | ...`
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      def mul_two(x: int) -> int:
          return x * 2
  
  
      runnable_1 = RunnableLambda(add_one)
      runnable_2 = RunnableLambda(mul_two)
      sequence = runnable_1.pipe(runnable_2)
      # Or equivalently:
      # sequence = runnable_1 | runnable_2
      # sequence = RunnableSequence(first=runnable_1, last=runnable_2)
      sequence.invoke(1)
      await sequence.ainvoke(1)
      # -> 4
  
      sequence.batch([1, 2, 3])
      await sequence.abatch([1, 2, 3])
      # -> [4, 6, 8]
      ```
  
  Args:
      *others: Other `Runnable` or `Runnable`-like objects to compose
      name: An optional name for the resulting `RunnableSequence`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'others': 'typing.Union[langchain_core.runnables.base.Runnable[typing.Any, ~Other], collections.abc.Callable[[typing.Any], ~Other]]', 'name': 'str | None', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[TypeVar, TypeVar]'>"}
##### `stream(self, input: 'Input', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'Iterator[Output]'`
  Default implementation of `stream`, which calls `invoke`.
  
  Subclasses must override this method if they support streaming output.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': '-Input', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[+Output]'}
##### `transform(self, input: 'Iterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'Iterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of transform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.Iterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[+Output]'}
##### `with_alisteners(self, *, on_start: 'AsyncListener | None' = None, on_end: 'AsyncListener | None' = None, on_error: 'AsyncListener | None' = None) -> 'Runnable[Input, Output]'`
  Bind async lifecycle listeners to a `Runnable`.
  
  Returns a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called asynchronously before the `Runnable` starts running,
          with the `Run` object.
      on_end: Called asynchronously after the `Runnable` finishes running,
          with the `Run` object.
      on_error: Called asynchronously if the `Runnable` throws an error,
          with the `Run` object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda, Runnable
      from datetime import datetime, timezone
      import time
      import asyncio
  
  
      def format_t(timestamp: float) -> str:
          return datetime.fromtimestamp(timestamp, tz=timezone.utc).isoformat()
  
  
      async def test_runnable(time_to_sleep: int):
          print(f"Runnable[{time_to_sleep}s]: starts at {format_t(time.time())}")
          await asyncio.sleep(time_to_sleep)
          print(f"Runnable[{time_to_sleep}s]: ends at {format_t(time.time())}")
  
  
      async def fn_start(run_obj: Runnable):
          print(f"on start callback starts at {format_t(time.time())}")
          await asyncio.sleep(3)
          print(f"on start callback ends at {format_t(time.time())}")
  
  
      async def fn_end(run_obj: Runnable):
          print(f"on end callback starts at {format_t(time.time())}")
          await asyncio.sleep(2)
          print(f"on end callback ends at {format_t(time.time())}")
  
  
      runnable = RunnableLambda(test_runnable).with_alisteners(
          on_start=fn_start, on_end=fn_end
      )
  
  
      async def concurrent_runs():
          await asyncio.gather(runnable.ainvoke(2), runnable.ainvoke(3))
  
  
      asyncio.run(concurrent_runs())
      # Result:
      # on start callback starts at 2025-03-01T07:05:22.875378+00:00
      # on start callback starts at 2025-03-01T07:05:22.875495+00:00
      # on start callback ends at 2025-03-01T07:05:25.878862+00:00
      # on start callback ends at 2025-03-01T07:05:25.878947+00:00
      # Runnable[2s]: starts at 2025-03-01T07:05:25.879392+00:00
      # Runnable[3s]: starts at 2025-03-01T07:05:25.879804+00:00
      # Runnable[2s]: ends at 2025-03-01T07:05:27.881998+00:00
      # on end callback starts at 2025-03-01T07:05:27.882360+00:00
      # Runnable[3s]: ends at 2025-03-01T07:05:28.881737+00:00
      # on end callback starts at 2025-03-01T07:05:28.882428+00:00
      # on end callback ends at 2025-03-01T07:05:29.883893+00:00
      # on end callback ends at 2025-03-01T07:05:30.884831+00:00
      ```
##### `with_config(self, config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Runnable[Input, Output]'`
  Bind config to a `Runnable`, returning a new `Runnable`.
  
  Args:
      config: The config to bind to the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A new `Runnable` with the config bound.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}
##### `with_fallbacks(self, fallbacks: 'Sequence[Runnable[Input, Output]]', *, exceptions_to_handle: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), exception_key: 'str | None' = None) -> 'RunnableWithFallbacksT[Input, Output]'`
  Add fallbacks to a `Runnable`, returning a new `Runnable`.
  
  The new `Runnable` will try the original `Runnable`, and then each fallback
  in order, upon failures.
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
  
  Example:
      ```python
      from typing import Iterator
  
      from langchain_core.runnables import RunnableGenerator
  
  
      def _generate_immediate_error(input: Iterator) -> Iterator[str]:
          raise ValueError()
          yield ""
  
  
      def _generate(input: Iterator) -> Iterator[str]:
          yield from "foo bar"
  
  
      runnable = RunnableGenerator(_generate_immediate_error).with_fallbacks(
          [RunnableGenerator(_generate)]
      )
      print("".join(runnable.stream({})))  # foo bar
      ```
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
##### `with_listeners(self, *, on_start: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_end: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_error: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None) -> 'Runnable[Input, Output]'`
  Bind lifecycle listeners to a `Runnable`, returning a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called before the `Runnable` starts running, with the `Run`
          object.
      on_end: Called after the `Runnable` finishes running, with the `Run`
          object.
      on_error: Called if the `Runnable` throws an error, with the `Run`
          object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
      from langchain_core.tracers.schemas import Run
  
      import time
  
  
      def test_runnable(time_to_sleep: int):
          time.sleep(time_to_sleep)
  
  
      def fn_start(run_obj: Run):
          print("start_time:", run_obj.start_time)
  
  
      def fn_end(run_obj: Run):
          print("end_time:", run_obj.end_time)
  
  
      chain = RunnableLambda(test_runnable).with_listeners(
          on_start=fn_start, on_end=fn_end
      )
      chain.invoke(2)
      ```
##### `with_retry(self, *, retry_if_exception_type: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), wait_exponential_jitter: 'bool' = True, exponential_jitter_params: 'ExponentialJitterParams | None' = None, stop_after_attempt: 'int' = 3) -> 'Runnable[Input, Output]'`
  Create a new `Runnable` that retries the original `Runnable` on exceptions.
  
  Args:
      retry_if_exception_type: A tuple of exception types to retry on.
      wait_exponential_jitter: Whether to add jitter to the wait
          time between retries.
      stop_after_attempt: The maximum number of attempts to make before
          giving up.
      exponential_jitter_params: Parameters for
          `tenacity.wait_exponential_jitter`. Namely: `initial`, `max`,
          `exp_base`, and `jitter` (all `float` values).
  
  Returns:
      A new `Runnable` that retries the original `Runnable` on exceptions.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
      count = 0
  
  
      def _lambda(x: int) -> None:
          global count
          count = count + 1
          if x == 1:
              raise ValueError("x is 1")
          else:
              pass
  
  
      runnable = RunnableLambda(_lambda)
      try:
          runnable.with_retry(
              stop_after_attempt=2,
              retry_if_exception_type=(ValueError,),
          ).invoke(1)
      except ValueError:
          pass
  
      assert count == 2
      ```
##### `with_types(self, *, input_type: 'type[Input] | None' = None, output_type: 'type[Output] | None' = None) -> 'Runnable[Input, Output]'`
  Bind input and output types to a `Runnable`, returning a new `Runnable`.
  
  Args:
      input_type: The input type to bind to the `Runnable`.
      output_type: The output type to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the types bound.
*类型提示*: {'input_type': 'type[-Input] | None', 'output_type': 'type[+Output] | None', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}


## 函数
###### 函数: `create_react_agent`
**签名**: `create_react_agent(model: Union[str, langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]], langchain_core.messages.base.BaseMessage | str], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], langchain_core.language_models.chat_models.BaseChatModel], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], collections.abc.Awaitable[langchain_core.language_models.chat_models.BaseChatModel]], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]], langchain_core.messages.base.BaseMessage]], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], collections.abc.Awaitable[langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]], langchain_core.messages.base.BaseMessage]]]], tools: collections.abc.Sequence[langchain_core.tools.base.BaseTool | collections.abc.Callable | dict[str, typing.Any]] | langgraph.prebuilt.tool_node.ToolNode, *, prompt: Union[langchain_core.messages.system.SystemMessage, str, collections.abc.Callable[[~StateSchema], langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]]], langchain_core.runnables.base.Runnable[~StateSchema, langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, Any]]], NoneType] = None, response_format: dict | type[pydantic.main.BaseModel] | tuple[str, dict | type[pydantic.main.BaseModel]] | None = None, pre_model_hook: Union[langchain_core.runnables.base.Runnable[-Input, +Output], collections.abc.Callable[[-Input], +Output], collections.abc.Callable[[-Input], collections.abc.Awaitable[+Output]], collections.abc.Callable[[collections.abc.Iterator[-Input]], collections.abc.Iterator[+Output]], collections.abc.Callable[[collections.abc.AsyncIterator[-Input]], collections.abc.AsyncIterator[+Output]], langchain_core.runnables.base._RunnableCallableSync[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsync[-Input, +Output], langchain_core.runnables.base._RunnableCallableIterator[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsyncIterator[-Input, +Output], collections.abc.Mapping[str, Any], langgraph._internal._runnable._RunnableWithWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithStore[-Input, +Output], langgraph._internal._runnable._RunnableWithWriterStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriterStore[-Input, +Output], NoneType] = None, post_model_hook: Union[langchain_core.runnables.base.Runnable[-Input, +Output], collections.abc.Callable[[-Input], +Output], collections.abc.Callable[[-Input], collections.abc.Awaitable[+Output]], collections.abc.Callable[[collections.abc.Iterator[-Input]], collections.abc.Iterator[+Output]], collections.abc.Callable[[collections.abc.AsyncIterator[-Input]], collections.abc.AsyncIterator[+Output]], langchain_core.runnables.base._RunnableCallableSync[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsync[-Input, +Output], langchain_core.runnables.base._RunnableCallableIterator[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsyncIterator[-Input, +Output], collections.abc.Mapping[str, Any], langgraph._internal._runnable._RunnableWithWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithStore[-Input, +Output], langgraph._internal._runnable._RunnableWithWriterStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriterStore[-Input, +Output], NoneType] = None, state_schema: type[~StateSchema] | None = None, context_schema: type[typing.Any] | None = None, checkpointer: None | bool | langgraph.checkpoint.base.BaseCheckpointSaver = None, store: langgraph.store.base.BaseStore | None = None, interrupt_before: list[str] | None = None, interrupt_after: list[str] | None = None, debug: bool = False, version: Literal['v1', 'v2'] = 'v2', name: str | None = None, **deprecated_kwargs: Any) -> langgraph.graph.state.CompiledStateGraph`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/typing_extensions.py`

**描述**:
  Creates an agent graph that calls tools in a loop until a stopping condition is met.
  
  For more details on using `create_react_agent`, visit [Agents](https://langchain-ai.github.io/langgraph/agents/overview/) documentation.
  
  Args:
      model: The language model for the agent. Supports static and dynamic
          model selection.
  
          - **Static model**: A chat model instance (e.g.,
              [`ChatOpenAI`][langchain_openai.ChatOpenAI]) or string identifier (e.g.,
              `"openai:gpt-4"`)
          - **Dynamic model**: A callable with signature
              `(state, runtime) -> BaseChatModel` that returns different models
              based on runtime context
  
              If the model has tools bound via `bind_tools` or other configurations,
              the return type should be a `Runnable[LanguageModelInput, BaseMessage]`
              Coroutines are also supported, allowing for asynchronous model selection.
  
          Dynamic functions receive graph state and runtime, enabling
          context-dependent model selection. Must return a `BaseChatModel`
          instance. For tool calling, bind tools using `.bind_tools()`.
          Bound tools must be a subset of the `tools` parameter.
  
          !!! example "Dynamic model"
  
              ```python
              from dataclasses import dataclass
  
              @dataclass
              class ModelContext:
                  model_name: str = "gpt-3.5-turbo"
  
              # Instantiate models globally
              gpt4_model = ChatOpenAI(model="gpt-4")
              gpt35_model = ChatOpenAI(model="gpt-3.5-turbo")
  
              def select_model(state: AgentState, runtime: Runtime[ModelContext]) -> ChatOpenAI:
                  model_name = runtime.context.model_name
                  model = gpt4_model if model_name == "gpt-4" else gpt35_model
                  return model.bind_tools(tools)
              ```
  
          !!! note "Dynamic Model Requirements"
  
              Ensure returned models have appropriate tools bound via
              `.bind_tools()` and support required functionality. Bound tools
              must be a subset of those specified in the `tools` parameter.
  
      tools: A list of tools or a `ToolNode` instance.
          If an empty list is provided, the agent will consist of a single LLM node without tool calling.
      prompt: An optional prompt for the LLM. Can take a few different forms:
  
          - `str`: This is converted to a `SystemMessage` and added to the beginning of the list of messages in `state["messages"]`.
          - `SystemMessage`: this is added to the beginning of the list of messages in `state["messages"]`.
          - `Callable`: This function should take in full graph state and the output is then passed to the language model.
          - `Runnable`: This runnable should take in full graph state and the output is then passed to the language model.
  
      response_format: An optional schema for the final agent output.
  
          If provided, output will be formatted to match the given schema and returned in the 'structured_response' state key.
  
          If not provided, `structured_response` will not be present in the output state.
  
          Can be passed in as:
  
          - An OpenAI function/tool schema,
          - A JSON Schema,
          - A TypedDict class,
          - A Pydantic class.
          - A tuple `(prompt, schema)`, where schema is one of the above.
              The prompt will be used together with the model that is being used to
              generate the structured response.
  
          !!! Important
              `response_format` requires the model to support `.with_structured_output`
  
          !!! Note
              The graph will make a separate call to the LLM to generate the structured response after the agent loop is finished.
              This is not the only strategy to get structured responses, see more options in [this guide](https://langchain-ai.github.io/langgraph/how-tos/react-agent-structured-output/).
  
      pre_model_hook: An optional node to add before the `agent` node (i.e., the node that calls the LLM).
          Useful for managing long message histories (e.g., message trimming, summarization, etc.).
          Pre-model hook must be a callable or a runnable that takes in current graph state and returns a state update in the form of
              ```python
              # At least one of `messages` or `llm_input_messages` MUST be provided
              {
                  # If provided, will UPDATE the `messages` in the state
                  "messages": [RemoveMessage(id=REMOVE_ALL_MESSAGES), ...],
                  # If provided, will be used as the input to the LLM,
                  # and will NOT UPDATE `messages` in the state
                  "llm_input_messages": [...],
                  # Any other state keys that need to be propagated
                  ...
              }
              ```
  
          !!! Important
              At least one of `messages` or `llm_input_messages` MUST be provided and will be used as an input to the `agent` node.
              The rest of the keys will be added to the graph state.
  
          !!! Warning
              If you are returning `messages` in the pre-model hook, you should OVERWRITE the `messages` key by doing the following:
  
              ```python
              {
                  "messages": [RemoveMessage(id=REMOVE_ALL_MESSAGES), *new_messages]
                  ...
              }
              ```
      post_model_hook: An optional node to add after the `agent` node (i.e., the node that calls the LLM).
          Useful for implementing human-in-the-loop, guardrails, validation, or other post-processing.
          Post-model hook must be a callable or a runnable that takes in current graph state and returns a state update.
  
          !!! Note
              Only available with `version="v2"`.
      state_schema: An optional state schema that defines graph state.
          Must have `messages` and `remaining_steps` keys.
          Defaults to `AgentState` that defines those two keys.
          !!! Note
              `remaining_steps` is used to limit the number of steps the react agent can take.
              Calculated roughly as `recursion_limit` - `total_steps_taken`.
              If `remaining_steps` is less than 2 and tool calls are present in the response,
              the react agent will return a final AI Message with
              the content "Sorry, need more steps to process this request.".
              No `GraphRecusionError` will be raised in this case.
  
      context_schema: An optional schema for runtime context.
      checkpointer: An optional checkpoint saver object. This is used for persisting
          the state of the graph (e.g., as chat memory) for a single thread (e.g., a single conversation).
      store: An optional store object. This is used for persisting data
          across multiple threads (e.g., multiple conversations / users).
      interrupt_before: An optional list of node names to interrupt before.
          Should be one of the following: `"agent"`, `"tools"`.
  
          This is useful if you want to add a user confirmation or other interrupt before taking an action.
      interrupt_after: An optional list of node names to interrupt after.
          Should be one of the following: `"agent"`, `"tools"`.
  
          This is useful if you want to return directly or run additional processing on an output.
      debug: A flag indicating whether to enable debug mode.
      version: Determines the version of the graph to create.
  
          Can be one of:
  
          - `"v1"`: The tool node processes a single message. All tool
              calls in the message are executed in parallel within the tool node.
          - `"v2"`: The tool node processes a tool call.
              Tool calls are distributed across multiple instances of the tool
              node using the [Send](https://langchain-ai.github.io/langgraph/concepts/low_level/#send)
              API.
      name: An optional name for the `CompiledStateGraph`.
          This name will be automatically used when adding ReAct agent graph to another graph as a subgraph node -
          particularly useful for building multi-agent systems.
  
  !!! warning "`config_schema` Deprecated"
      The `config_schema` parameter is deprecated in v0.6.0 and support will be removed in v2.0.0.
      Please use `context_schema` instead to specify the schema for run-scoped context.
  
  
  Returns:
      A compiled LangChain `Runnable` that can be used for chat interactions.
  
  The "agent" node calls the language model with the messages list (after applying the prompt).
  If the resulting AIMessage contains `tool_calls`, the graph will then call the ["tools"][langgraph.prebuilt.tool_node.ToolNode].
  The "tools" node executes the tools (1 tool per `tool_call`) and adds the responses to the messages list
  as `ToolMessage` objects. The agent node then calls the language model again.
  The process repeats until no more `tool_calls` are present in the response.
  The agent then returns the full list of messages as a dictionary containing the key `'messages'`.
  
  ``` mermaid
      sequenceDiagram
          participant U as User
          participant A as LLM
          participant T as Tools
          U->>A: Initial input
          Note over A: Prompt + LLM
          loop while tool_calls present
              A->>T: Execute tools
              T-->>A: ToolMessage for each tool_calls
          end
          A->>U: Return final state
  ```
  
  Example:
      ```python
      from langgraph.prebuilt import create_react_agent
  
      def check_weather(location: str) -> str:
          '''Return the weather forecast for the specified location.'''
          return f"It's always sunny in {location}"
  
      graph = create_react_agent(
          "anthropic:claude-3-7-sonnet-latest",
          tools=[check_weather],
          prompt="You are a helpful assistant",
      )
      inputs = {"messages": [{"role": "user", "content": "what is the weather in sf"}]}
      for chunk in graph.stream(inputs, stream_mode="updates"):
          print(chunk)
      ```

**类型提示**:
- `model`: typing.Union[str, langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]], langchain_core.messages.base.BaseMessage | str], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], langchain_core.language_models.chat_models.BaseChatModel], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], collections.abc.Awaitable[langchain_core.language_models.chat_models.BaseChatModel]], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]], langchain_core.messages.base.BaseMessage]], collections.abc.Callable[[~StateSchema, langgraph.runtime.Runtime[~ContextT]], collections.abc.Awaitable[langchain_core.runnables.base.Runnable[langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]], langchain_core.messages.base.BaseMessage]]]]
- `tools`: collections.abc.Sequence[langchain_core.tools.base.BaseTool | collections.abc.Callable | dict[str, typing.Any]] | langgraph.prebuilt.tool_node.ToolNode
- `prompt`: typing.Union[langchain_core.messages.system.SystemMessage, str, collections.abc.Callable[[~StateSchema], langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]]], langchain_core.runnables.base.Runnable[~StateSchema, langchain_core.prompt_values.PromptValue | str | collections.abc.Sequence[langchain_core.messages.base.BaseMessage | list[str] | tuple[str, str] | str | dict[str, typing.Any]]], NoneType]
- `response_format`: dict | type[pydantic.main.BaseModel] | tuple[str, dict | type[pydantic.main.BaseModel]] | None
- `pre_model_hook`: typing.Union[langchain_core.runnables.base.Runnable[-Input, +Output], collections.abc.Callable[[-Input], +Output], collections.abc.Callable[[-Input], collections.abc.Awaitable[+Output]], collections.abc.Callable[[collections.abc.Iterator[-Input]], collections.abc.Iterator[+Output]], collections.abc.Callable[[collections.abc.AsyncIterator[-Input]], collections.abc.AsyncIterator[+Output]], langchain_core.runnables.base._RunnableCallableSync[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsync[-Input, +Output], langchain_core.runnables.base._RunnableCallableIterator[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsyncIterator[-Input, +Output], collections.abc.Mapping[str, typing.Any], langgraph._internal._runnable._RunnableWithWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithStore[-Input, +Output], langgraph._internal._runnable._RunnableWithWriterStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriterStore[-Input, +Output], NoneType]
- `post_model_hook`: typing.Union[langchain_core.runnables.base.Runnable[-Input, +Output], collections.abc.Callable[[-Input], +Output], collections.abc.Callable[[-Input], collections.abc.Awaitable[+Output]], collections.abc.Callable[[collections.abc.Iterator[-Input]], collections.abc.Iterator[+Output]], collections.abc.Callable[[collections.abc.AsyncIterator[-Input]], collections.abc.AsyncIterator[+Output]], langchain_core.runnables.base._RunnableCallableSync[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsync[-Input, +Output], langchain_core.runnables.base._RunnableCallableIterator[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsyncIterator[-Input, +Output], collections.abc.Mapping[str, typing.Any], langgraph._internal._runnable._RunnableWithWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithStore[-Input, +Output], langgraph._internal._runnable._RunnableWithWriterStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriterStore[-Input, +Output], NoneType]
- `state_schema`: type[~StateSchema] | None
- `context_schema`: type[typing.Any] | None
- `checkpointer`: None | bool | langgraph.checkpoint.base.BaseCheckpointSaver
- `store`: langgraph.store.base.BaseStore | None
- `interrupt_before`: list[str] | None
- `interrupt_after`: list[str] | None
- `debug`: <class 'bool'>
- `version`: typing.Literal['v1', 'v2']
- `name`: str | None
- `deprecated_kwargs`: typing.Any
- `return`: <class 'langgraph.graph.state.CompiledStateGraph'>

###### 函数: `tools_condition`
**签名**: `tools_condition(state: 'list[AnyMessage] | dict[str, Any] | BaseModel', messages_key: 'str' = 'messages') -> "Literal['tools', '__end__']"`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/prebuilt/tool_node.py`

**描述**:
  Conditional routing function for tool-calling workflows.
  
  This utility function implements the standard conditional logic for ReAct-style
  agents: if the last `AIMessage` contains tool calls, route to the tool execution
  node; otherwise, end the workflow. This pattern is fundamental to most tool-calling
  agent architectures.
  
  The function handles multiple state formats commonly used in LangGraph applications,
  making it flexible for different graph designs while maintaining consistent behavior.
  
  Args:
      state: The current graph state to examine for tool calls. Supported formats:
          - Dictionary containing a messages key (for `StateGraph`)
          - `BaseModel` instance with a messages attribute
      messages_key: The key or attribute name containing the message list in the state.
          This allows customization for graphs using different state schemas.
  
  Returns:
      Either `'tools'` if tool calls are present in the last `AIMessage`, or `'__end__'`
          to terminate the workflow. These are the standard routing destinations for
          tool-calling conditional edges.
  
  Raises:
      ValueError: If no messages can be found in the provided state format.
  
  Example:
      Basic usage in a ReAct agent:
  
      ```python
      from langgraph.graph import StateGraph
      from langchain.tools import ToolNode
      from langchain.tools.tool_node import tools_condition
      from typing_extensions import TypedDict
  
  
      class State(TypedDict):
          messages: list
  
  
      graph = StateGraph(State)
      graph.add_node("llm", call_model)
      graph.add_node("tools", ToolNode([my_tool]))
      graph.add_conditional_edges(
          "llm",
          tools_condition,  # Routes to "tools" or "__end__"
          {"tools": "tools", "__end__": "__end__"},
      )
      ```
  
      Custom messages key:
  
      ```python
      def custom_condition(state):
          return tools_condition(state, messages_key="chat_history")
      ```
  
  !!! note
      This function is designed to work seamlessly with `ToolNode` and standard
      LangGraph patterns. It expects the last message to be an `AIMessage` when
      tool calls are present, which is the standard output format for tool-calling
      language models.

**类型提示**:
- `state`: list[typing.Union[langchain_core.messages.ai.AIMessage, langchain_core.messages.human.HumanMessage, langchain_core.messages.chat.ChatMessage, langchain_core.messages.system.SystemMessage, langchain_core.messages.function.FunctionMessage, langchain_core.messages.tool.ToolMessage, langchain_core.messages.ai.AIMessageChunk, langchain_core.messages.human.HumanMessageChunk, langchain_core.messages.chat.ChatMessageChunk, langchain_core.messages.system.SystemMessageChunk, langchain_core.messages.function.FunctionMessageChunk, langchain_core.messages.tool.ToolMessageChunk]] | dict[str, typing.Any] | pydantic.main.BaseModel
- `messages_key`: <class 'str'>
- `return`: typing.Literal['tools', '__end__']

#### 模块: `langgraph.pregel`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/__init__.py`


## 子模块
###### 模块: `langgraph.pregel.debug`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/debug.py`


## 类
######## 类: `CheckpointPayload`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/debug.py`

**描述**:
  dict() -> new empty dictionary
  dict(mapping) -> new dictionary initialized from a mapping object's
      (key, value) pairs
  dict(iterable) -> new dictionary initialized as if via:
      d = {}
      for k, v in iterable:
          d[k] = v
  dict(**kwargs) -> new dictionary initialized with the name=value pairs
      in the keyword argument list.  For example:  dict(one=1, two=2)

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

######## 类: `CheckpointTask`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/debug.py`

**描述**:
  dict() -> new empty dictionary
  dict(mapping) -> new dictionary initialized from a mapping object's
      (key, value) pairs
  dict(iterable) -> new dictionary initialized as if via:
      d = {}
      for k, v in iterable:
          d[k] = v
  dict(**kwargs) -> new dictionary initialized with the name=value pairs
      in the keyword argument list.  For example:  dict(one=1, two=2)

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

######## 类: `TaskPayload`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/debug.py`

**描述**:
  dict() -> new empty dictionary
  dict(mapping) -> new dictionary initialized from a mapping object's
      (key, value) pairs
  dict(iterable) -> new dictionary initialized as if via:
      d = {}
      for k, v in iterable:
          d[k] = v
  dict(**kwargs) -> new dictionary initialized with the name=value pairs
      in the keyword argument list.  For example:  dict(one=1, two=2)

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

######## 类: `TaskResultPayload`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/debug.py`

**描述**:
  dict() -> new empty dictionary
  dict(mapping) -> new dictionary initialized from a mapping object's
      (key, value) pairs
  dict(iterable) -> new dictionary initialized as if via:
      d = {}
      for k, v in iterable:
          d[k] = v
  dict(**kwargs) -> new dictionary initialized with the name=value pairs
      in the keyword argument list.  For example:  dict(one=1, two=2)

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
######## 函数: `get_bolded_text`
**签名**: `get_bolded_text(text: 'str') -> 'str'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/debug.py`

**描述**:
Get bolded text.

**类型提示**:
- `text`: <class 'str'>
- `return`: <class 'str'>

######## 函数: `get_colored_text`
**签名**: `get_colored_text(text: 'str', color: 'str') -> 'str'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/debug.py`

**描述**:
Get colored text.

**类型提示**:
- `text`: <class 'str'>
- `color`: <class 'str'>
- `return`: <class 'str'>

######## 函数: `is_multiple_channel_write`
**签名**: `is_multiple_channel_write(value: 'Any') -> 'bool'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/debug.py`

**描述**:
Return True if the payload already wraps multiple writes from the same channel.

**类型提示**:
- `value`: typing.Any
- `return`: <class 'bool'>

######## 函数: `map_debug_checkpoint`
**签名**: `map_debug_checkpoint(config: 'RunnableConfig', channels: 'Mapping[str, BaseChannel]', stream_channels: 'str | Sequence[str]', metadata: 'CheckpointMetadata', tasks: 'Iterable[PregelExecutableTask]', pending_writes: 'list[PendingWrite]', parent_config: 'RunnableConfig | None', output_keys: 'str | Sequence[str]') -> 'Iterator[CheckpointPayload]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/debug.py`

**描述**:
Produce "checkpoint" events for stream_mode=debug.

**类型提示**:
- `config`: <class 'langchain_core.runnables.config.RunnableConfig'>
- `channels`: collections.abc.Mapping[str, langgraph.channels.base.BaseChannel]
- `stream_channels`: str | collections.abc.Sequence[str]
- `metadata`: <class 'langgraph.checkpoint.base.CheckpointMetadata'>
- `tasks`: collections.abc.Iterable[langgraph.types.PregelExecutableTask]
- `pending_writes`: list[tuple[str, str, typing.Any]]
- `parent_config`: langchain_core.runnables.config.RunnableConfig | None
- `output_keys`: str | collections.abc.Sequence[str]
- `return`: collections.abc.Iterator[langgraph.pregel.debug.CheckpointPayload]

######## 函数: `map_debug_task_results`
**签名**: `map_debug_task_results(task_tup: 'tuple[PregelExecutableTask, Sequence[tuple[str, Any]]]', stream_keys: 'str | Sequence[str]') -> 'Iterator[TaskResultPayload]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/debug.py`

**描述**:
Produce "task_result" events for stream_mode=debug.

**类型提示**:
- `task_tup`: tuple[langgraph.types.PregelExecutableTask, collections.abc.Sequence[tuple[str, typing.Any]]]
- `stream_keys`: str | collections.abc.Sequence[str]
- `return`: collections.abc.Iterator[langgraph.pregel.debug.TaskResultPayload]

######## 函数: `map_debug_tasks`
**签名**: `map_debug_tasks(tasks: 'Iterable[PregelExecutableTask]') -> 'Iterator[TaskPayload]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/debug.py`

**描述**:
Produce "task" events for stream_mode=debug.

**类型提示**:
- `tasks`: collections.abc.Iterable[langgraph.types.PregelExecutableTask]
- `return`: collections.abc.Iterator[langgraph.pregel.debug.TaskPayload]

######## 函数: `map_task_result_writes`
**签名**: `map_task_result_writes(writes: 'Sequence[tuple[str, Any]]') -> 'dict[str, Any]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/debug.py`

**描述**:
  Folds task writes into a result dict and aggregates multiple writes to the same channel.
  
  If the channel contains a single write, we record the write in the result dict as `{channel: write}`
  If the channel contains multiple writes, we record the writes in the result dict as `{channel: {'$writes': [write1, write2, ...]}}`

**类型提示**:
- `writes`: collections.abc.Sequence[tuple[str, typing.Any]]
- `return`: dict[str, typing.Any]

######## 函数: `rm_pregel_keys`
**签名**: `rm_pregel_keys(config: 'RunnableConfig | None') -> 'RunnableConfig | None'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/debug.py`

**描述**:
Remove pregel-specific keys from the config.

**类型提示**:
- `config`: langchain_core.runnables.config.RunnableConfig | None
- `return`: langchain_core.runnables.config.RunnableConfig | None

######## 函数: `tasks_w_writes`
**签名**: `tasks_w_writes(tasks: 'Iterable[PregelTask | PregelExecutableTask]', pending_writes: 'list[PendingWrite] | None', states: 'dict[str, RunnableConfig | StateSnapshot] | None', output_keys: 'str | Sequence[str]') -> 'tuple[PregelTask, ...]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/debug.py`

**描述**:
Apply writes / subgraph states to tasks to be returned in a StateSnapshot.

**类型提示**:
- `tasks`: collections.abc.Iterable[langgraph.types.PregelTask | langgraph.types.PregelExecutableTask]
- `pending_writes`: list[tuple[str, str, typing.Any]] | None
- `states`: dict[str, langchain_core.runnables.config.RunnableConfig | langgraph.types.StateSnapshot] | None
- `output_keys`: str | collections.abc.Sequence[str]
- `return`: tuple[langgraph.types.PregelTask, ...]

###### 模块: `langgraph.pregel.main`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/main.py`


## 类
######## 类: `NodeBuilder`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/main.py`

**方法**:
##### `add_cache_policy(self, policy: 'CachePolicy') -> 'Self'`
Adds cache policies to the node.
*类型提示*: {'policy': "<class 'langgraph.types.CachePolicy'>", 'return': 'typing.Self'}
##### `add_retry_policies(self, *policies: 'RetryPolicy') -> 'Self'`
Adds retry policies to the node.
*类型提示*: {'policies': "<class 'langgraph.types.RetryPolicy'>", 'return': 'typing.Self'}
##### `build(self) -> 'PregelNode'`
Builds the node.
*类型提示*: {'return': "<class 'langgraph.pregel._read.PregelNode'>"}
##### `do(self, node: 'RunnableLike') -> 'Self'`
Adds the specified node.
*类型提示*: {'node': 'typing.Union[langchain_core.runnables.base.Runnable[-Input, +Output], collections.abc.Callable[[-Input], +Output], collections.abc.Callable[[-Input], collections.abc.Awaitable[+Output]], collections.abc.Callable[[collections.abc.Iterator[-Input]], collections.abc.Iterator[+Output]], collections.abc.Callable[[collections.abc.AsyncIterator[-Input]], collections.abc.AsyncIterator[+Output]], langchain_core.runnables.base._RunnableCallableSync[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsync[-Input, +Output], langchain_core.runnables.base._RunnableCallableIterator[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsyncIterator[-Input, +Output], collections.abc.Mapping[str, typing.Any], langgraph._internal._runnable._RunnableWithWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithStore[-Input, +Output], langgraph._internal._runnable._RunnableWithWriterStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriterStore[-Input, +Output]]', 'return': 'typing.Self'}
##### `meta(self, *tags: 'str', **metadata: 'Any') -> 'Self'`
Add tags or metadata to the node.
*类型提示*: {'tags': "<class 'str'>", 'metadata': 'typing.Any', 'return': 'typing.Self'}
##### `read_from(self, *channels: 'str') -> 'Self'`
Adds the specified channels to read from, without subscribing to them.
*类型提示*: {'channels': "<class 'str'>", 'return': 'typing.Self'}
##### `subscribe_only(self, channel: 'str') -> 'Self'`
Subscribe to a single channel.
*类型提示*: {'channel': "<class 'str'>", 'return': 'typing.Self'}
##### `subscribe_to(self, *channels: 'str', read: 'bool' = True) -> 'Self'`
  Add channels to subscribe to.
  
  Node will be invoked when any of these channels are updated, with a dict of the
  channel values as input.
  
  Args:
      channels: Channel name(s) to subscribe to
      read: If `True`, the channels will be included in the input to the node.
          Otherwise, they will trigger the node without being sent in input.
  
  Returns:
      Self for chaining
*类型提示*: {'channels': "<class 'str'>", 'read': "<class 'bool'>", 'return': 'typing.Self'}
##### `write_to(self, *channels: 'str | ChannelWriteEntry', **kwargs: '_WriteValue') -> 'Self'`
  Add channel writes.
  
  Args:
      *channels: Channel names to write to.
      **kwargs: Channel name and value mappings.
  
  Returns:
      Self for chaining
*类型提示*: {'channels': 'str | langgraph.pregel._write.ChannelWriteEntry', 'kwargs': 'collections.abc.Callable[[-Input], +Output] | typing.Any', 'return': 'typing.Self'}

######## 类: `Pregel`(PregelProtocol, Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/main.py`

**描述**:
  Pregel manages the runtime behavior for LangGraph applications.
  
  ## Overview
  
  Pregel combines [**actors**](https://en.wikipedia.org/wiki/Actor_model)
  and **channels** into a single application.
  **Actors** read data from channels and write data to channels.
  Pregel organizes the execution of the application into multiple steps,
  following the **Pregel Algorithm**/**Bulk Synchronous Parallel** model.
  
  Each step consists of three phases:
  
  - **Plan**: Determine which **actors** to execute in this step. For example,
      in the first step, select the **actors** that subscribe to the special
      **input** channels; in subsequent steps,
      select the **actors** that subscribe to channels updated in the previous step.
  - **Execution**: Execute all selected **actors** in parallel,
      until all complete, or one fails, or a timeout is reached. During this
      phase, channel updates are invisible to actors until the next step.
  - **Update**: Update the channels with the values written by the **actors**
      in this step.
  
  Repeat until no **actors** are selected for execution, or a maximum number of
  steps is reached.
  
  ## Actors
  
  An **actor** is a `PregelNode`.
  It subscribes to channels, reads data from them, and writes data to them.
  It can be thought of as an **actor** in the Pregel algorithm.
  `PregelNodes` implement LangChain's
  Runnable interface.
  
  ## Channels
  
  Channels are used to communicate between actors (`PregelNodes`).
  Each channel has a value type, an update type, and an update function – which
  takes a sequence of updates and
  modifies the stored value. Channels can be used to send data from one chain to
  another, or to send data from a chain to itself in a future step. LangGraph
  provides a number of built-in channels:
  
  ### Basic channels: LastValue and Topic
  
  - `LastValue`: The default channel, stores the last value sent to the channel,
     useful for input and output values, or for sending data from one step to the next
  - `Topic`: A configurable PubSub Topic, useful for sending multiple values
     between *actors*, or for accumulating output. Can be configured to deduplicate
     values, and/or to accumulate values over the course of multiple steps.
  
  ### Advanced channels: Context and BinaryOperatorAggregate
  
  - `Context`: exposes the value of a context manager, managing its lifecycle.
      Useful for accessing external resources that require setup and/or teardown. e.g.
      `client = Context(httpx.Client)`
  - `BinaryOperatorAggregate`: stores a persistent value, updated by applying
      a binary operator to the current value and each update
      sent to the channel, useful for computing aggregates over multiple steps. e.g.
      `total = BinaryOperatorAggregate(int, operator.add)`
  
  ## Examples
  
  Most users will interact with Pregel via a
  [StateGraph (Graph API)][langgraph.graph.StateGraph] or via an
  [entrypoint (Functional API)][langgraph.func.entrypoint].
  
  However, for **advanced** use cases, Pregel can be used directly. If you're
  not sure whether you need to use Pregel directly, then the answer is probably no
  - you should use the Graph API or Functional API instead. These are higher-level
  interfaces that will compile down to Pregel under the hood.
  
  Here are some examples to give you a sense of how it works:
  
  Example: Single node application
      ```python
      from langgraph.channels import EphemeralValue
      from langgraph.pregel import Pregel, NodeBuilder
  
      node1 = (
          NodeBuilder().subscribe_only("a")
          .do(lambda x: x + x)
          .write_to("b")
      )
  
      app = Pregel(
          nodes={"node1": node1},
          channels={
              "a": EphemeralValue(str),
              "b": EphemeralValue(str),
          },
          input_channels=["a"],
          output_channels=["b"],
      )
  
      app.invoke({"a": "foo"})
      ```
  
      ```con
      {'b': 'foofoo'}
      ```
  
  Example: Using multiple nodes and multiple output channels
      ```python
      from langgraph.channels import LastValue, EphemeralValue
      from langgraph.pregel import Pregel, NodeBuilder
  
      node1 = (
          NodeBuilder().subscribe_only("a")
          .do(lambda x: x + x)
          .write_to("b")
      )
  
      node2 = (
          NodeBuilder().subscribe_to("b")
          .do(lambda x: x["b"] + x["b"])
          .write_to("c")
      )
  
  
      app = Pregel(
          nodes={"node1": node1, "node2": node2},
          channels={
              "a": EphemeralValue(str),
              "b": LastValue(str),
              "c": EphemeralValue(str),
          },
          input_channels=["a"],
          output_channels=["b", "c"],
      )
  
      app.invoke({"a": "foo"})
      ```
  
      ```con
      {'b': 'foofoo', 'c': 'foofoofoofoo'}
      ```
  
  Example: Using a Topic channel
      ```python
      from langgraph.channels import LastValue, EphemeralValue, Topic
      from langgraph.pregel import Pregel, NodeBuilder
  
      node1 = (
          NodeBuilder().subscribe_only("a")
          .do(lambda x: x + x)
          .write_to("b", "c")
      )
  
      node2 = (
          NodeBuilder().subscribe_only("b")
          .do(lambda x: x + x)
          .write_to("c")
      )
  
  
      app = Pregel(
          nodes={"node1": node1, "node2": node2},
          channels={
              "a": EphemeralValue(str),
              "b": EphemeralValue(str),
              "c": Topic(str, accumulate=True),
          },
          input_channels=["a"],
          output_channels=["c"],
      )
  
      app.invoke({"a": "foo"})
      ```
  
      ```pycon
      {"c": ["foofoo", "foofoofoofoo"]}
      ```
  
  Example: Using a `BinaryOperatorAggregate` channel
      ```python
      from langgraph.channels import EphemeralValue, BinaryOperatorAggregate
      from langgraph.pregel import Pregel, NodeBuilder
  
  
      node1 = (
          NodeBuilder().subscribe_only("a")
          .do(lambda x: x + x)
          .write_to("b", "c")
      )
  
      node2 = (
          NodeBuilder().subscribe_only("b")
          .do(lambda x: x + x)
          .write_to("c")
      )
  
  
      def reducer(current, update):
          if current:
              return current + " | " + update
          else:
              return update
  
  
      app = Pregel(
          nodes={"node1": node1, "node2": node2},
          channels={
              "a": EphemeralValue(str),
              "b": EphemeralValue(str),
              "c": BinaryOperatorAggregate(str, operator=reducer),
          },
          input_channels=["a"],
          output_channels=["c"],
      )
  
      app.invoke({"a": "foo"})
      ```
  
      ```con
      {'c': 'foofoo | foofoofoofoo'}
      ```
  
  Example: Introducing a cycle
      This example demonstrates how to introduce a cycle in the graph, by having
      a chain write to a channel it subscribes to.
  
      Execution will continue until a `None` value is written to the channel.
  
      ```python
      from langgraph.channels import EphemeralValue
      from langgraph.pregel import Pregel, NodeBuilder, ChannelWriteEntry
  
      example_node = (
          NodeBuilder()
          .subscribe_only("value")
          .do(lambda x: x + x if len(x) < 10 else None)
          .write_to(ChannelWriteEntry(channel="value", skip_none=True))
      )
  
      app = Pregel(
          nodes={"example_node": example_node},
          channels={
              "value": EphemeralValue(str),
          },
          input_channels=["value"],
          output_channels=["value"],
      )
  
      app.invoke({"value": "a"})
      ```
  
      ```con
      {'value': 'aaaaaaaaaaaaaaaa'}
      ```

**属性**:
- `cache`: NoneType
- `cache_policy`: NoneType
- `checkpointer`: NoneType
- `config`: NoneType
- `context_schema`: NoneType
- `name`: str
- `retry_policy`: tuple
- `step_timeout`: NoneType
- `store`: NoneType
- `stream_channels`: NoneType
- `stream_eager`: bool
- `stream_mode`: str

**特性 (Properties)**:
- `InputType`
- `OutputType`
- `config_specs` - List configurable fields for this `Runnable`.
- `input_schema` - The type of input this `Runnable` accepts specified as a Pydantic model.
- `output_schema` -   Output schema.
  
          The type of output this `Runnable` produces specified as a Pydantic model.
- `stream_channels_asis`
- `stream_channels_list`

**方法**:
##### `abatch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs `ainvoke` in parallel using `asyncio.gather`.
  
  The default implementation of `batch` works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `abatch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'AsyncIterator[tuple[int, Output | Exception]]'`
  Run `ainvoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A tuple of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `abulk_update_state(self, config: 'RunnableConfig', supersteps: 'Sequence[Sequence[StateUpdate]]') -> 'RunnableConfig'`
  Asynchronously apply updates to the graph state in bulk. Requires a checkpointer to be set.
  
  Args:
      config: The config to apply the updates to.
      supersteps: A list of supersteps, each including a list of updates to apply sequentially to a graph state.
  
          Each update is a tuple of the form `(values, as_node, task_id)` where `task_id` is optional.
  
  Raises:
      ValueError: If no checkpointer is set or no updates are provided.
      InvalidUpdateError: If an invalid update is provided.
  
  Returns:
      RunnableConfig: The updated config.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'supersteps': 'collections.abc.Sequence[collections.abc.Sequence[langgraph.types.StateUpdate]]', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `aclear_cache(self, nodes: 'Sequence[str] | None' = None) -> 'None'`
Asynchronously clear the cache for the given nodes.
*类型提示*: {'nodes': 'collections.abc.Sequence[str] | None', 'return': "<class 'NoneType'>"}
##### `aget_graph(self, config: 'RunnableConfig | None' = None, *, xray: 'int | bool' = False) -> 'Graph'`
Return a drawable representation of the computation graph.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'xray': 'int | bool', 'return': "<class 'langchain_core.runnables.graph.Graph'>"}
##### `aget_state(self, config: 'RunnableConfig', *, subgraphs: 'bool' = False) -> 'StateSnapshot'`
Get the current state of the graph.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'subgraphs': "<class 'bool'>", 'return': "<class 'langgraph.types.StateSnapshot'>"}
##### `aget_state_history(self, config: 'RunnableConfig', *, filter: 'dict[str, Any] | None' = None, before: 'RunnableConfig | None' = None, limit: 'int | None' = None) -> 'AsyncIterator[StateSnapshot]'`
Asynchronously get the history of the state of the graph.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'filter': 'dict[str, typing.Any] | None', 'before': 'langchain_core.runnables.config.RunnableConfig | None', 'limit': 'int | None', 'return': 'collections.abc.AsyncIterator[langgraph.types.StateSnapshot]'}
##### `aget_subgraphs(self, *, namespace: 'str | None' = None, recurse: 'bool' = False) -> 'AsyncIterator[tuple[str, PregelProtocol]]'`
  Get the subgraphs of the graph.
  
  Args:
      namespace: The namespace to filter the subgraphs by.
      recurse: Whether to recurse into the subgraphs.
          If `False`, only the immediate subgraphs will be returned.
  
  Returns:
      An iterator of the `(namespace, subgraph)` pairs.
*类型提示*: {'namespace': 'str | None', 'recurse': "<class 'bool'>", 'return': 'collections.abc.AsyncIterator[tuple[str, langgraph.pregel.protocol.PregelProtocol]]'}
##### `ainvoke(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, stream_mode: 'StreamMode' = 'values', print_mode: 'StreamMode | Sequence[StreamMode]' = (), output_keys: 'str | Sequence[str] | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None, durability: 'Durability | None' = None, **kwargs: 'Any') -> 'dict[str, Any] | Any'`
  Asynchronously run the graph with a single input and config.
  
  Args:
      input: The input data for the graph. It can be a dictionary or any other type.
      config: The configuration for the graph run.
      context: The static context to use for the run.
          !!! version-added "Added in version 0.6.0"
      stream_mode: The stream mode for the graph run.
      print_mode: Accepts the same values as `stream_mode`, but only prints the output to the console, for debugging purposes.
  
          Does not affect the output of the graph in any way.
      output_keys: The output keys to retrieve from the graph run.
      interrupt_before: The nodes to interrupt the graph run before.
      interrupt_after: The nodes to interrupt the graph run after.
      durability: The durability mode for the graph execution, defaults to `"async"`.
  
          Options are:
  
          - `"sync"`: Changes are persisted synchronously before the next step starts.
          - `"async"`: Changes are persisted asynchronously while the next step executes.
          - `"exit"`: Changes are persisted only when the graph exits.
      **kwargs: Additional keyword arguments to pass to the graph run.
  
  Returns:
      The output of the graph run. If `stream_mode` is `"values"`, it returns the latest output.
      If `stream_mode` is not `"values"`, it returns a list of output chunks.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'stream_mode': "typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']", 'print_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']]]", 'output_keys': 'str | collections.abc.Sequence[str] | None', 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'durability': "typing.Optional[typing.Literal['sync', 'async', 'exit']]", 'kwargs': 'typing.Any', 'return': 'dict[str, typing.Any] | typing.Any'}
##### `as_tool(self, args_schema: 'type[BaseModel] | None' = None, *, name: 'str | None' = None, description: 'str | None' = None, arg_types: 'dict[str, type] | None' = None) -> 'BaseTool'`
  .. beta::
     This API is in beta and may change in the future.
  
  Create a `BaseTool` from a `Runnable`.
  
  `as_tool` will instantiate a `BaseTool` with a name, description, and
  `args_schema` from a `Runnable`. Where possible, schemas are inferred
  from `runnable.get_input_schema`.
  
  Alternatively (e.g., if the `Runnable` takes a dict as input and the specific
  `dict` keys are not typed), the schema can be specified directly with
  `args_schema`.
  
  You can also pass `arg_types` to just specify the required arguments and their
  types.
  
  Args:
      args_schema: The schema for the tool.
      name: The name of the tool.
      description: The description of the tool.
      arg_types: A dictionary of argument names to types.
  
  Returns:
      A `BaseTool` instance.
  
  !!! example "`TypedDict` input"
  
      ```python
      from typing_extensions import TypedDict
      from langchain_core.runnables import RunnableLambda
  
  
      class Args(TypedDict):
          a: int
          b: list[int]
  
  
      def f(x: Args) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool()
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `args_schema`"
  
      ```python
      from typing import Any
      from pydantic import BaseModel, Field
      from langchain_core.runnables import RunnableLambda
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
      class FSchema(BaseModel):
          """Apply a function to an integer and list of integers."""
  
          a: int = Field(..., description="Integer")
          b: list[int] = Field(..., description="List of ints")
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(FSchema)
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `arg_types`"
  
      ```python
      from typing import Any
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(arg_types={"a": int, "b": list[int]})
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`str` input"
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: str) -> str:
          return x + "a"
  
  
      def g(x: str) -> str:
          return x + "z"
  
  
      runnable = RunnableLambda(f) | g
      as_tool = runnable.as_tool()
      as_tool.invoke("b")
      ```
##### `assign(self, **kwargs: 'Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any] | Mapping[str, Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any]]') -> 'RunnableSerializable[Any, Any]'`
  Assigns new fields to the `dict` output of this `Runnable`.
  
  ```python
  from langchain_core.language_models.fake import FakeStreamingListLLM
  from langchain_core.output_parsers import StrOutputParser
  from langchain_core.prompts import SystemMessagePromptTemplate
  from langchain_core.runnables import Runnable
  from operator import itemgetter
  
  prompt = (
      SystemMessagePromptTemplate.from_template("You are a nice assistant.")
      + "{question}"
  )
  model = FakeStreamingListLLM(responses=["foo-lish"])
  
  chain: Runnable = prompt | model | {"str": StrOutputParser()}
  
  chain_with_assign = chain.assign(hello=itemgetter("str") | model)
  
  print(chain_with_assign.input_schema.model_json_schema())
  # {'title': 'PromptInput', 'type': 'object', 'properties':
  {'question': {'title': 'Question', 'type': 'string'}}}
  print(chain_with_assign.output_schema.model_json_schema())
  # {'title': 'RunnableSequenceOutput', 'type': 'object', 'properties':
  {'str': {'title': 'Str',
  'type': 'string'}, 'hello': {'title': 'Hello', 'type': 'string'}}}
  ```
  
  Args:
      **kwargs: A mapping of keys to `Runnable` or `Runnable`-like objects
          that will be invoked with the entire output dict of this `Runnable`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'kwargs': 'typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any], collections.abc.Mapping[str, typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any]]]]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `astream(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, stream_mode: 'StreamMode | Sequence[StreamMode] | None' = None, print_mode: 'StreamMode | Sequence[StreamMode]' = (), output_keys: 'str | Sequence[str] | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None, durability: 'Durability | None' = None, subgraphs: 'bool' = False, debug: 'bool | None' = None, **kwargs: 'Unpack[DeprecatedKwargs]') -> 'AsyncIterator[dict[str, Any] | Any]'`
  Asynchronously stream graph steps for a single input.
  
  Args:
      input: The input to the graph.
      config: The configuration to use for the run.
      context: The static context to use for the run.
          !!! version-added "Added in version 0.6.0"
      stream_mode: The mode to stream output, defaults to `self.stream_mode`.
  
          Options are:
  
          - `"values"`: Emit all values in the state after each step, including interrupts.
              When used with functional API, values are emitted once at the end of the workflow.
          - `"updates"`: Emit only the node or task names and updates returned by the nodes or tasks after each step.
              If multiple updates are made in the same step (e.g. multiple nodes are run) then those updates are emitted separately.
          - `"custom"`: Emit custom data from inside nodes or tasks using `StreamWriter`.
          - `"messages"`: Emit LLM messages token-by-token together with metadata for any LLM invocations inside nodes or tasks.
              - Will be emitted as 2-tuples `(LLM token, metadata)`.
          - `"checkpoints"`: Emit an event when a checkpoint is created, in the same format as returned by `get_state()`.
          - `"tasks"`: Emit events when tasks start and finish, including their results and errors.
          - `"debug"`: Emit debug events with as much information as possible for each step.
  
          You can pass a list as the `stream_mode` parameter to stream multiple modes at once.
          The streamed outputs will be tuples of `(mode, data)`.
  
          See [LangGraph streaming guide](https://docs.langchain.com/oss/python/langgraph/streaming) for more details.
      print_mode: Accepts the same values as `stream_mode`, but only prints the output to the console, for debugging purposes.
  
          Does not affect the output of the graph in any way.
      output_keys: The keys to stream, defaults to all non-context channels.
      interrupt_before: Nodes to interrupt before, defaults to all nodes in the graph.
      interrupt_after: Nodes to interrupt after, defaults to all nodes in the graph.
      durability: The durability mode for the graph execution, defaults to `"async"`.
  
          Options are:
  
          - `"sync"`: Changes are persisted synchronously before the next step starts.
          - `"async"`: Changes are persisted asynchronously while the next step executes.
          - `"exit"`: Changes are persisted only when the graph exits.
      subgraphs: Whether to stream events from inside subgraphs, defaults to `False`.
  
          If `True`, the events will be emitted as tuples `(namespace, data)`,
          or `(namespace, mode, data)` if `stream_mode` is a list,
          where `namespace` is a tuple with the path to the node where a subgraph is invoked,
          e.g. `("parent_node:<task_id>", "child_node:<task_id>")`.
  
          See [LangGraph streaming guide](https://docs.langchain.com/oss/python/langgraph/streaming) for more details.
  
  Yields:
      The output of each step in the graph. The output shape depends on the `stream_mode`.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'stream_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']], NoneType]", 'print_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']]]", 'output_keys': 'str | collections.abc.Sequence[str] | None', 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'durability': "typing.Optional[typing.Literal['sync', 'async', 'exit']]", 'subgraphs': "<class 'bool'>", 'debug': 'bool | None', 'kwargs': 'typing.Unpack[langgraph._internal._typing.DeprecatedKwargs]', 'return': 'collections.abc.AsyncIterator[dict[str, typing.Any] | typing.Any]'}
##### `astream_events(self, input: 'Any', config: 'RunnableConfig | None' = None, *, version: "Literal['v1', 'v2']" = 'v2', include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[StreamEvent]'`
  Generate a stream of events.
  
  Use to create an iterator over `StreamEvent` that provide real-time information
  about the progress of the `Runnable`, including `StreamEvent` from intermediate
  results.
  
  A `StreamEvent` is a dictionary with the following schema:
  
  - `event`: Event names are of the format:
      `on_[runnable_type]_(start|stream|end)`.
  - `name`: The name of the `Runnable` that generated the event.
  - `run_id`: Randomly generated ID associated with the given execution of the
      `Runnable` that emitted the event. A child `Runnable` that gets invoked as
      part of the execution of a parent `Runnable` is assigned its own unique ID.
  - `parent_ids`: The IDs of the parent runnables that generated the event. The
      root `Runnable` will have an empty list. The order of the parent IDs is from
      the root to the immediate parent. Only available for v2 version of the API.
      The v1 version of the API will return an empty list.
  - `tags`: The tags of the `Runnable` that generated the event.
  - `metadata`: The metadata of the `Runnable` that generated the event.
  - `data`: The data associated with the event. The contents of this field
      depend on the type of event. See the table below for more details.
  
  Below is a table that illustrates some events that might be emitted by various
  chains. Metadata fields have been omitted from the table for brevity.
  Chain definitions have been included after the table.
  
  !!! note
      This reference table is for the v2 version of the schema.
  
  | event                  | name                 | chunk                               | input                                             | output                                              |
  | ---------------------- | -------------------- | ----------------------------------- | ------------------------------------------------- | --------------------------------------------------- |
  | `on_chat_model_start`  | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   |                                                     |
  | `on_chat_model_stream` | `'[model name]'`     | `AIMessageChunk(content="hello")`   |                                                   |                                                     |
  | `on_chat_model_end`    | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   | `AIMessageChunk(content="hello world")`             |
  | `on_llm_start`         | `'[model name]'`     |                                     | `{'input': 'hello'}`                              |                                                     |
  | `on_llm_stream`        | `'[model name]'`     | `'Hello' `                          |                                                   |                                                     |
  | `on_llm_end`           | `'[model name]'`     |                                     | `'Hello human!'`                                  |                                                     |
  | `on_chain_start`       | `'format_docs'`      |                                     |                                                   |                                                     |
  | `on_chain_stream`      | `'format_docs'`      | `'hello world!, goodbye world!'`    |                                                   |                                                     |
  | `on_chain_end`         | `'format_docs'`      |                                     | `[Document(...)]`                                 | `'hello world!, goodbye world!'`                    |
  | `on_tool_start`        | `'some_tool'`        |                                     | `{"x": 1, "y": "2"}`                              |                                                     |
  | `on_tool_end`          | `'some_tool'`        |                                     |                                                   | `{"x": 1, "y": "2"}`                                |
  | `on_retriever_start`   | `'[retriever name]'` |                                     | `{"query": "hello"}`                              |                                                     |
  | `on_retriever_end`     | `'[retriever name]'` |                                     | `{"query": "hello"}`                              | `[Document(...), ..]`                               |
  | `on_prompt_start`      | `'[template_name]'`  |                                     | `{"question": "hello"}`                           |                                                     |
  | `on_prompt_end`        | `'[template_name]'`  |                                     | `{"question": "hello"}`                           | `ChatPromptValue(messages: [SystemMessage, ...])`   |
  
  In addition to the standard events, users can also dispatch custom events (see example below).
  
  Custom events will be only be surfaced with in the v2 version of the API!
  
  A custom event has following format:
  
  | Attribute   | Type   | Description                                                                                               |
  | ----------- | ------ | --------------------------------------------------------------------------------------------------------- |
  | `name`      | `str`  | A user defined name for the event.                                                                        |
  | `data`      | `Any`  | The data associated with the event. This can be anything, though we suggest making it JSON serializable.  |
  
  Here are declarations associated with the standard events shown above:
  
  `format_docs`:
  
  ```python
  def format_docs(docs: list[Document]) -> str:
      '''Format the docs.'''
      return ", ".join([doc.page_content for doc in docs])
  
  
  format_docs = RunnableLambda(format_docs)
  ```
  
  `some_tool`:
  
  ```python
  @tool
  def some_tool(x: int, y: str) -> dict:
      '''Some_tool.'''
      return {"x": x, "y": y}
  ```
  
  `prompt`:
  
  ```python
  template = ChatPromptTemplate.from_messages(
      [
          ("system", "You are Cat Agent 007"),
          ("human", "{question}"),
      ]
  ).with_config({"run_name": "my_template", "tags": ["my_template"]})
  ```
  
  !!! example
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      async def reverse(s: str) -> str:
          return s[::-1]
  
  
      chain = RunnableLambda(func=reverse)
  
      events = [
          event async for event in chain.astream_events("hello", version="v2")
      ]
  
      # Will produce the following events
      # (run_id, and parent_ids has been omitted for brevity):
      [
          {
              "data": {"input": "hello"},
              "event": "on_chain_start",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"chunk": "olleh"},
              "event": "on_chain_stream",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"output": "olleh"},
              "event": "on_chain_end",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
      ]
      ```
  
  ```python title="Dispatch custom event"
  from langchain_core.callbacks.manager import (
      adispatch_custom_event,
  )
  from langchain_core.runnables import RunnableLambda, RunnableConfig
  import asyncio
  
  
  async def slow_thing(some_input: str, config: RunnableConfig) -> str:
      """Do something that takes a long time."""
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 1 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 2 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      return "Done"
  
  slow_thing = RunnableLambda(slow_thing)
  
  async for event in slow_thing.astream_events("some_input", version="v2"):
      print(event)
  ```
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      version: The version of the schema to use, either `'v2'` or `'v1'`.
  
          Users should use `'v2'`.
  
          `'v1'` is for backwards compatibility and will be deprecated
          in `0.4.0`.
  
          No default will be assigned until the API is stabilized.
          custom events will only be surfaced in `'v2'`.
      include_names: Only include events from `Runnable` objects with matching names.
      include_types: Only include events from `Runnable` objects with matching types.
      include_tags: Only include events from `Runnable` objects with matching tags.
      exclude_names: Exclude events from `Runnable` objects with matching names.
      exclude_types: Exclude events from `Runnable` objects with matching types.
      exclude_tags: Exclude events from `Runnable` objects with matching tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
          These will be passed to `astream_log` as this implementation
          of `astream_events` is built on top of `astream_log`.
  
  Yields:
      An async stream of `StreamEvent`.
  
  Raises:
      NotImplementedError: If the version is not `'v1'` or `'v2'`.
##### `astream_log(self, input: 'Any', config: 'RunnableConfig | None' = None, *, diff: 'bool' = True, with_streamed_output_list: 'bool' = True, include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[RunLogPatch] | AsyncIterator[RunLog]'`
  Stream all output from a `Runnable`, as reported to the callback system.
  
  This includes all inner runs of LLMs, Retrievers, Tools, etc.
  
  Output is streamed as Log objects, which include a list of
  Jsonpatch ops that describe how the state of the run has changed in each
  step, and the final state of the run.
  
  The Jsonpatch ops can be applied in order to construct state.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      diff: Whether to yield diffs between each step or the current state.
      with_streamed_output_list: Whether to yield the `streamed_output` list.
      include_names: Only include logs with these names.
      include_types: Only include logs with these types.
      include_tags: Only include logs with these tags.
      exclude_names: Exclude logs with these names.
      exclude_types: Exclude logs with these types.
      exclude_tags: Exclude logs with these tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A `RunLogPatch` or `RunLog` object.
##### `atransform(self, input: 'AsyncIterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'AsyncIterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of atransform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An async iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.AsyncIterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[+Output]'}
##### `aupdate_state(self, config: 'RunnableConfig', values: 'dict[str, Any] | Any', as_node: 'str | None' = None, task_id: 'str | None' = None) -> 'RunnableConfig'`
  Asynchronously update the state of the graph with the given values, as if they came from
  node `as_node`. If `as_node` is not provided, it will be set to the last node
  that updated the state, if not ambiguous.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'values': 'dict[str, typing.Any] | typing.Any', 'as_node': 'str | None', 'task_id': 'str | None', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `batch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs invoke in parallel using a thread pool executor.
  
  The default implementation of batch works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`. The config supports
          standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work
          to do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `batch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'Iterator[tuple[int, Output | Exception]]'`
  Run `invoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      Tuples of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `bind(self, **kwargs: 'Any') -> 'Runnable[Input, Output]'`
  Bind arguments to a `Runnable`, returning a new `Runnable`.
  
  Useful when a `Runnable` in a chain requires an argument that is not
  in the output of the previous `Runnable` or included in the user input.
  
  Args:
      **kwargs: The arguments to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the arguments bound.
  
  Example:
      ```python
      from langchain_ollama import ChatOllama
      from langchain_core.output_parsers import StrOutputParser
  
      model = ChatOllama(model="llama3.1")
  
      # Without bind
      chain = model | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two three four five.'
  
      # With bind
      chain = model.bind(stop=["three"]) | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two'
      ```
*类型提示*: {'kwargs': 'typing.Any', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}
##### `bulk_update_state(self, config: 'RunnableConfig', supersteps: 'Sequence[Sequence[StateUpdate]]') -> 'RunnableConfig'`
  Apply updates to the graph state in bulk. Requires a checkpointer to be set.
  
  Args:
      config: The config to apply the updates to.
      supersteps: A list of supersteps, each including a list of updates to apply sequentially to a graph state.
  
          Each update is a tuple of the form `(values, as_node, task_id)` where `task_id` is optional.
  
  Raises:
      ValueError: If no checkpointer is set or no updates are provided.
      InvalidUpdateError: If an invalid update is provided.
  
  Returns:
      RunnableConfig: The updated config.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'supersteps': 'collections.abc.Sequence[collections.abc.Sequence[langgraph.types.StateUpdate]]', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `clear_cache(self, nodes: 'Sequence[str] | None' = None) -> 'None'`
Clear the cache for the given nodes.
*类型提示*: {'nodes': 'collections.abc.Sequence[str] | None', 'return': "<class 'NoneType'>"}
##### `config_schema(self, *, include: 'Sequence[str] | None' = None) -> 'type[BaseModel]'`
  The type of config this `Runnable` accepts specified as a Pydantic model.
  
  To mark a field as configurable, see the `configurable_fields`
  and `configurable_alternatives` methods.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A Pydantic model that can be used to validate config.
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `copy(self, update: 'dict[str, Any] | None' = None) -> 'Self'`
*类型提示*: {'update': 'dict[str, typing.Any] | None', 'return': 'typing.Self'}
##### `get_config_jsonschema(self, *, include: 'Sequence[str] | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the config of the `Runnable`.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A JSON schema that represents the config of the `Runnable`.
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'dict[str, typing.Any]'}
##### `get_context_jsonschema(self) -> 'dict[str, Any] | None'`
*类型提示*: {'return': 'dict[str, typing.Any] | None'}
##### `get_graph(self, config: 'RunnableConfig | None' = None, *, xray: 'int | bool' = False) -> 'Graph'`
Return a drawable representation of the computation graph.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'xray': 'int | bool', 'return': "<class 'langchain_core.runnables.graph.Graph'>"}
##### `get_input_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the input to the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the input to the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_input_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_input_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate input to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic input schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an input schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate input.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_name(self, suffix: 'str | None' = None, *, name: 'str | None' = None) -> 'str'`
  Get the name of the `Runnable`.
  
  Args:
      suffix: An optional suffix to append to the name.
      name: An optional name to use instead of the `Runnable`'s name.
  
  Returns:
      The name of the `Runnable`.
*类型提示*: {'suffix': 'str | None', 'name': 'str | None', 'return': "<class 'str'>"}
##### `get_output_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the output of the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the output of the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_output_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_output_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate output to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic output schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an output schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate output.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_prompts(self, config: 'RunnableConfig | None' = None) -> 'list[BasePromptTemplate]'`
Return a list of prompts used by this `Runnable`.
##### `get_state(self, config: 'RunnableConfig', *, subgraphs: 'bool' = False) -> 'StateSnapshot'`
Get the current state of the graph.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'subgraphs': "<class 'bool'>", 'return': "<class 'langgraph.types.StateSnapshot'>"}
##### `get_state_history(self, config: 'RunnableConfig', *, filter: 'dict[str, Any] | None' = None, before: 'RunnableConfig | None' = None, limit: 'int | None' = None) -> 'Iterator[StateSnapshot]'`
Get the history of the state of the graph.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'filter': 'dict[str, typing.Any] | None', 'before': 'langchain_core.runnables.config.RunnableConfig | None', 'limit': 'int | None', 'return': 'collections.abc.Iterator[langgraph.types.StateSnapshot]'}
##### `get_subgraphs(self, *, namespace: 'str | None' = None, recurse: 'bool' = False) -> 'Iterator[tuple[str, PregelProtocol]]'`
  Get the subgraphs of the graph.
  
  Args:
      namespace: The namespace to filter the subgraphs by.
      recurse: Whether to recurse into the subgraphs.
          If `False`, only the immediate subgraphs will be returned.
  
  Returns:
      An iterator of the `(namespace, subgraph)` pairs.
*类型提示*: {'namespace': 'str | None', 'recurse': "<class 'bool'>", 'return': 'collections.abc.Iterator[tuple[str, langgraph.pregel.protocol.PregelProtocol]]'}
##### `invoke(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, stream_mode: 'StreamMode' = 'values', print_mode: 'StreamMode | Sequence[StreamMode]' = (), output_keys: 'str | Sequence[str] | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None, durability: 'Durability | None' = None, **kwargs: 'Any') -> 'dict[str, Any] | Any'`
  Run the graph with a single input and config.
  
  Args:
      input: The input data for the graph. It can be a dictionary or any other type.
      config: The configuration for the graph run.
      context: The static context to use for the run.
          !!! version-added "Added in version 0.6.0"
      stream_mode: The stream mode for the graph run.
      print_mode: Accepts the same values as `stream_mode`, but only prints the output to the console, for debugging purposes.
  
          Does not affect the output of the graph in any way.
      output_keys: The output keys to retrieve from the graph run.
      interrupt_before: The nodes to interrupt the graph run before.
      interrupt_after: The nodes to interrupt the graph run after.
      durability: The durability mode for the graph execution, defaults to `"async"`.
  
          Options are:
  
          - `"sync"`: Changes are persisted synchronously before the next step starts.
          - `"async"`: Changes are persisted asynchronously while the next step executes.
          - `"exit"`: Changes are persisted only when the graph exits.
      **kwargs: Additional keyword arguments to pass to the graph run.
  
  Returns:
      The output of the graph run. If `stream_mode` is `"values"`, it returns the latest output.
      If `stream_mode` is not `"values"`, it returns a list of output chunks.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'stream_mode': "typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']", 'print_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']]]", 'output_keys': 'str | collections.abc.Sequence[str] | None', 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'durability': "typing.Optional[typing.Literal['sync', 'async', 'exit']]", 'kwargs': 'typing.Any', 'return': 'dict[str, typing.Any] | typing.Any'}
##### `map(self) -> 'Runnable[list[Input], list[Output]]'`
  Return a new `Runnable` that maps a list of inputs to a list of outputs.
  
  Calls `invoke` with each input.
  
  Returns:
      A new `Runnable` that maps a list of inputs to a list of outputs.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def _lambda(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(_lambda)
      print(runnable.map().invoke([1, 2, 3]))  # [2, 3, 4]
      ```
*类型提示*: {'return': 'langchain_core.runnables.base.Runnable[list[-Input], list[+Output]]'}
##### `pick(self, keys: 'str | list[str]') -> 'RunnableSerializable[Any, Any]'`
  Pick keys from the output `dict` of this `Runnable`.
  
  !!! example "Pick a single key"
  
      ```python
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
      chain = RunnableMap(str=as_str, json=as_json)
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3]}
  
      json_only_chain = chain.pick("json")
      json_only_chain.invoke("[1, 2, 3]")
      # -> [1, 2, 3]
      ```
  
  !!! example "Pick a list of keys"
  
      ```python
      from typing import Any
  
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
  
  
      def as_bytes(x: Any) -> bytes:
          return bytes(x, "utf-8")
  
  
      chain = RunnableMap(
          str=as_str, json=as_json, bytes=RunnableLambda(as_bytes)
      )
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
  
      json_and_bytes_chain = chain.pick(["json", "bytes"])
      json_and_bytes_chain.invoke("[1, 2, 3]")
      # -> {"json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
      ```
  
  Args:
      keys: A key or list of keys to pick from the output dict.
  
  Returns:
      a new `Runnable`.
*类型提示*: {'keys': 'str | list[str]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `pipe(self, *others: 'Runnable[Any, Other] | Callable[[Any], Other]', name: 'str | None' = None) -> 'RunnableSerializable[Input, Other]'`
  Pipe `Runnable` objects.
  
  Compose this `Runnable` with `Runnable`-like objects to make a
  `RunnableSequence`.
  
  Equivalent to `RunnableSequence(self, *others)` or `self | others[0] | ...`
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      def mul_two(x: int) -> int:
          return x * 2
  
  
      runnable_1 = RunnableLambda(add_one)
      runnable_2 = RunnableLambda(mul_two)
      sequence = runnable_1.pipe(runnable_2)
      # Or equivalently:
      # sequence = runnable_1 | runnable_2
      # sequence = RunnableSequence(first=runnable_1, last=runnable_2)
      sequence.invoke(1)
      await sequence.ainvoke(1)
      # -> 4
  
      sequence.batch([1, 2, 3])
      await sequence.abatch([1, 2, 3])
      # -> [4, 6, 8]
      ```
  
  Args:
      *others: Other `Runnable` or `Runnable`-like objects to compose
      name: An optional name for the resulting `RunnableSequence`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'others': 'typing.Union[langchain_core.runnables.base.Runnable[typing.Any, ~Other], collections.abc.Callable[[typing.Any], ~Other]]', 'name': 'str | None', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[TypeVar, TypeVar]'>"}
##### `stream(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, stream_mode: 'StreamMode | Sequence[StreamMode] | None' = None, print_mode: 'StreamMode | Sequence[StreamMode]' = (), output_keys: 'str | Sequence[str] | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None, durability: 'Durability | None' = None, subgraphs: 'bool' = False, debug: 'bool | None' = None, **kwargs: 'Unpack[DeprecatedKwargs]') -> 'Iterator[dict[str, Any] | Any]'`
  Stream graph steps for a single input.
  
  Args:
      input: The input to the graph.
      config: The configuration to use for the run.
      context: The static context to use for the run.
          !!! version-added "Added in version 0.6.0"
      stream_mode: The mode to stream output, defaults to `self.stream_mode`.
  
          Options are:
  
          - `"values"`: Emit all values in the state after each step, including interrupts.
              When used with functional API, values are emitted once at the end of the workflow.
          - `"updates"`: Emit only the node or task names and updates returned by the nodes or tasks after each step.
              If multiple updates are made in the same step (e.g. multiple nodes are run) then those updates are emitted separately.
          - `"custom"`: Emit custom data from inside nodes or tasks using `StreamWriter`.
          - `"messages"`: Emit LLM messages token-by-token together with metadata for any LLM invocations inside nodes or tasks.
              - Will be emitted as 2-tuples `(LLM token, metadata)`.
          - `"checkpoints"`: Emit an event when a checkpoint is created, in the same format as returned by `get_state()`.
          - `"tasks"`: Emit events when tasks start and finish, including their results and errors.
          - `"debug"`: Emit debug events with as much information as possible for each step.
  
          You can pass a list as the `stream_mode` parameter to stream multiple modes at once.
          The streamed outputs will be tuples of `(mode, data)`.
  
          See [LangGraph streaming guide](https://docs.langchain.com/oss/python/langgraph/streaming) for more details.
      print_mode: Accepts the same values as `stream_mode`, but only prints the output to the console, for debugging purposes.
  
          Does not affect the output of the graph in any way.
      output_keys: The keys to stream, defaults to all non-context channels.
      interrupt_before: Nodes to interrupt before, defaults to all nodes in the graph.
      interrupt_after: Nodes to interrupt after, defaults to all nodes in the graph.
      durability: The durability mode for the graph execution, defaults to `"async"`.
  
          Options are:
  
          - `"sync"`: Changes are persisted synchronously before the next step starts.
          - `"async"`: Changes are persisted asynchronously while the next step executes.
          - `"exit"`: Changes are persisted only when the graph exits.
      subgraphs: Whether to stream events from inside subgraphs, defaults to `False`.
  
          If `True`, the events will be emitted as tuples `(namespace, data)`,
          or `(namespace, mode, data)` if `stream_mode` is a list,
          where `namespace` is a tuple with the path to the node where a subgraph is invoked,
          e.g. `("parent_node:<task_id>", "child_node:<task_id>")`.
  
          See [LangGraph streaming guide](https://docs.langchain.com/oss/python/langgraph/streaming) for more details.
  
  Yields:
      The output of each step in the graph. The output shape depends on the `stream_mode`.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'stream_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']], NoneType]", 'print_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']]]", 'output_keys': 'str | collections.abc.Sequence[str] | None', 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'durability': "typing.Optional[typing.Literal['sync', 'async', 'exit']]", 'subgraphs': "<class 'bool'>", 'debug': 'bool | None', 'kwargs': 'typing.Unpack[langgraph._internal._typing.DeprecatedKwargs]', 'return': 'collections.abc.Iterator[dict[str, typing.Any] | typing.Any]'}
##### `transform(self, input: 'Iterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'Iterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of transform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.Iterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[+Output]'}
##### `update_state(self, config: 'RunnableConfig', values: 'dict[str, Any] | Any | None', as_node: 'str | None' = None, task_id: 'str | None' = None) -> 'RunnableConfig'`
  Update the state of the graph with the given values, as if they came from
  node `as_node`. If `as_node` is not provided, it will be set to the last node
  that updated the state, if not ambiguous.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'values': 'dict[str, typing.Any] | typing.Any | None', 'as_node': 'str | None', 'task_id': 'str | None', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `validate(self) -> 'Self'`
*类型提示*: {'return': 'typing.Self'}
##### `with_alisteners(self, *, on_start: 'AsyncListener | None' = None, on_end: 'AsyncListener | None' = None, on_error: 'AsyncListener | None' = None) -> 'Runnable[Input, Output]'`
  Bind async lifecycle listeners to a `Runnable`.
  
  Returns a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called asynchronously before the `Runnable` starts running,
          with the `Run` object.
      on_end: Called asynchronously after the `Runnable` finishes running,
          with the `Run` object.
      on_error: Called asynchronously if the `Runnable` throws an error,
          with the `Run` object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda, Runnable
      from datetime import datetime, timezone
      import time
      import asyncio
  
  
      def format_t(timestamp: float) -> str:
          return datetime.fromtimestamp(timestamp, tz=timezone.utc).isoformat()
  
  
      async def test_runnable(time_to_sleep: int):
          print(f"Runnable[{time_to_sleep}s]: starts at {format_t(time.time())}")
          await asyncio.sleep(time_to_sleep)
          print(f"Runnable[{time_to_sleep}s]: ends at {format_t(time.time())}")
  
  
      async def fn_start(run_obj: Runnable):
          print(f"on start callback starts at {format_t(time.time())}")
          await asyncio.sleep(3)
          print(f"on start callback ends at {format_t(time.time())}")
  
  
      async def fn_end(run_obj: Runnable):
          print(f"on end callback starts at {format_t(time.time())}")
          await asyncio.sleep(2)
          print(f"on end callback ends at {format_t(time.time())}")
  
  
      runnable = RunnableLambda(test_runnable).with_alisteners(
          on_start=fn_start, on_end=fn_end
      )
  
  
      async def concurrent_runs():
          await asyncio.gather(runnable.ainvoke(2), runnable.ainvoke(3))
  
  
      asyncio.run(concurrent_runs())
      # Result:
      # on start callback starts at 2025-03-01T07:05:22.875378+00:00
      # on start callback starts at 2025-03-01T07:05:22.875495+00:00
      # on start callback ends at 2025-03-01T07:05:25.878862+00:00
      # on start callback ends at 2025-03-01T07:05:25.878947+00:00
      # Runnable[2s]: starts at 2025-03-01T07:05:25.879392+00:00
      # Runnable[3s]: starts at 2025-03-01T07:05:25.879804+00:00
      # Runnable[2s]: ends at 2025-03-01T07:05:27.881998+00:00
      # on end callback starts at 2025-03-01T07:05:27.882360+00:00
      # Runnable[3s]: ends at 2025-03-01T07:05:28.881737+00:00
      # on end callback starts at 2025-03-01T07:05:28.882428+00:00
      # on end callback ends at 2025-03-01T07:05:29.883893+00:00
      # on end callback ends at 2025-03-01T07:05:30.884831+00:00
      ```
##### `with_config(self, config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Self'`
Create a copy of the Pregel object with an updated config.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'typing.Self'}
##### `with_fallbacks(self, fallbacks: 'Sequence[Runnable[Input, Output]]', *, exceptions_to_handle: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), exception_key: 'str | None' = None) -> 'RunnableWithFallbacksT[Input, Output]'`
  Add fallbacks to a `Runnable`, returning a new `Runnable`.
  
  The new `Runnable` will try the original `Runnable`, and then each fallback
  in order, upon failures.
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
  
  Example:
      ```python
      from typing import Iterator
  
      from langchain_core.runnables import RunnableGenerator
  
  
      def _generate_immediate_error(input: Iterator) -> Iterator[str]:
          raise ValueError()
          yield ""
  
  
      def _generate(input: Iterator) -> Iterator[str]:
          yield from "foo bar"
  
  
      runnable = RunnableGenerator(_generate_immediate_error).with_fallbacks(
          [RunnableGenerator(_generate)]
      )
      print("".join(runnable.stream({})))  # foo bar
      ```
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
##### `with_listeners(self, *, on_start: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_end: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_error: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None) -> 'Runnable[Input, Output]'`
  Bind lifecycle listeners to a `Runnable`, returning a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called before the `Runnable` starts running, with the `Run`
          object.
      on_end: Called after the `Runnable` finishes running, with the `Run`
          object.
      on_error: Called if the `Runnable` throws an error, with the `Run`
          object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
      from langchain_core.tracers.schemas import Run
  
      import time
  
  
      def test_runnable(time_to_sleep: int):
          time.sleep(time_to_sleep)
  
  
      def fn_start(run_obj: Run):
          print("start_time:", run_obj.start_time)
  
  
      def fn_end(run_obj: Run):
          print("end_time:", run_obj.end_time)
  
  
      chain = RunnableLambda(test_runnable).with_listeners(
          on_start=fn_start, on_end=fn_end
      )
      chain.invoke(2)
      ```
##### `with_retry(self, *, retry_if_exception_type: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), wait_exponential_jitter: 'bool' = True, exponential_jitter_params: 'ExponentialJitterParams | None' = None, stop_after_attempt: 'int' = 3) -> 'Runnable[Input, Output]'`
  Create a new `Runnable` that retries the original `Runnable` on exceptions.
  
  Args:
      retry_if_exception_type: A tuple of exception types to retry on.
      wait_exponential_jitter: Whether to add jitter to the wait
          time between retries.
      stop_after_attempt: The maximum number of attempts to make before
          giving up.
      exponential_jitter_params: Parameters for
          `tenacity.wait_exponential_jitter`. Namely: `initial`, `max`,
          `exp_base`, and `jitter` (all `float` values).
  
  Returns:
      A new `Runnable` that retries the original `Runnable` on exceptions.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
      count = 0
  
  
      def _lambda(x: int) -> None:
          global count
          count = count + 1
          if x == 1:
              raise ValueError("x is 1")
          else:
              pass
  
  
      runnable = RunnableLambda(_lambda)
      try:
          runnable.with_retry(
              stop_after_attempt=2,
              retry_if_exception_type=(ValueError,),
          ).invoke(1)
      except ValueError:
          pass
  
      assert count == 2
      ```
##### `with_types(self, *, input_type: 'type[Input] | None' = None, output_type: 'type[Output] | None' = None) -> 'Runnable[Input, Output]'`
  Bind input and output types to a `Runnable`, returning a new `Runnable`.
  
  Args:
      input_type: The input type to bind to the `Runnable`.
      output_type: The output type to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the types bound.
*类型提示*: {'input_type': 'type[-Input] | None', 'output_type': 'type[+Output] | None', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}

###### 模块: `langgraph.pregel.protocol`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/protocol.py`


## 类
######## 类: `PregelProtocol`(Runnable, Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/protocol.py`

**描述**:
  A unit of work that can be invoked, batched, streamed, transformed and composed.
  
  Key Methods
  ===========
  
  - `invoke`/`ainvoke`: Transforms a single input into an output.
  - `batch`/`abatch`: Efficiently transforms multiple inputs into outputs.
  - `stream`/`astream`: Streams output from a single input as it's produced.
  - `astream_log`: Streams output and selected intermediate results from an
      input.
  
  Built-in optimizations:
  
  - **Batch**: By default, batch runs invoke() in parallel using a thread pool
      executor. Override to optimize batching.
  
  - **Async**: Methods with `'a'` suffix are asynchronous. By default, they execute
      the sync counterpart using asyncio's thread pool.
      Override for native async.
  
  All methods accept an optional config argument, which can be used to configure
  execution, add tags and metadata for tracing and debugging etc.
  
  Runnables expose schematic information about their input, output and config via
  the `input_schema` property, the `output_schema` property and `config_schema`
  method.
  
  Composition
  ===========
  
  Runnable objects can be composed together to create chains in a declarative way.
  
  Any chain constructed this way will automatically have sync, async, batch, and
  streaming support.
  
  The main composition primitives are `RunnableSequence` and `RunnableParallel`.
  
  **`RunnableSequence`** invokes a series of runnables sequentially, with
  one Runnable's output serving as the next's input. Construct using
  the `|` operator or by passing a list of runnables to `RunnableSequence`.
  
  **`RunnableParallel`** invokes runnables concurrently, providing the same input
  to each. Construct it using a dict literal within a sequence or by passing a
  dict to `RunnableParallel`.
  
  
  For example,
  
  ```python
  from langchain_core.runnables import RunnableLambda
  
  # A RunnableSequence constructed using the `|` operator
  sequence = RunnableLambda(lambda x: x + 1) | RunnableLambda(lambda x: x * 2)
  sequence.invoke(1)  # 4
  sequence.batch([1, 2, 3])  # [4, 6, 8]
  
  
  # A sequence that contains a RunnableParallel constructed using a dict literal
  sequence = RunnableLambda(lambda x: x + 1) | {
      "mul_2": RunnableLambda(lambda x: x * 2),
      "mul_5": RunnableLambda(lambda x: x * 5),
  }
  sequence.invoke(1)  # {'mul_2': 4, 'mul_5': 10}
  ```
  
  Standard Methods
  ================
  
  All `Runnable`s expose additional methods that can be used to modify their
  behavior (e.g., add a retry policy, add lifecycle listeners, make them
  configurable, etc.).
  
  These methods will work on any `Runnable`, including `Runnable` chains
  constructed by composing other `Runnable`s.
  See the individual methods for details.
  
  For example,
  
  ```python
  from langchain_core.runnables import RunnableLambda
  
  import random
  
  def add_one(x: int) -> int:
      return x + 1
  
  
  def buggy_double(y: int) -> int:
      """Buggy code that will fail 70% of the time"""
      if random.random() > 0.3:
          print('This code failed, and will probably be retried!')  # noqa: T201
          raise ValueError('Triggered buggy code')
      return y * 2
  
  sequence = (
      RunnableLambda(add_one) |
      RunnableLambda(buggy_double).with_retry( # Retry on failure
          stop_after_attempt=10,
          wait_exponential_jitter=False
      )
  )
  
  print(sequence.input_schema.model_json_schema()) # Show inferred input schema
  print(sequence.output_schema.model_json_schema()) # Show inferred output schema
  print(sequence.invoke(2)) # invoke the sequence (note the retry above!!)
  ```
  
  Debugging and tracing
  =====================
  
  As the chains get longer, it can be useful to be able to see intermediate results
  to debug and trace the chain.
  
  You can set the global debug flag to True to enable debug output for all chains:
  
  ```python
  from langchain_core.globals import set_debug
  
  set_debug(True)
  ```
  
  Alternatively, you can pass existing or custom callbacks to any given chain:
  
  ```python
  from langchain_core.tracers import ConsoleCallbackHandler
  
  chain.invoke(..., config={"callbacks": [ConsoleCallbackHandler()]})
  ```
  
  For a UI (and much more) checkout [LangSmith](https://docs.langchain.com/langsmith/home).

**特性 (Properties)**:
- `InputType` -   Input type.
  
          The type of input this `Runnable` accepts specified as a type annotation.
  
          Raises:
              TypeError: If the input type cannot be inferred.
- `OutputType` -   Output Type.
  
          The type of output this `Runnable` produces specified as a type annotation.
  
          Raises:
              TypeError: If the output type cannot be inferred.
- `config_specs` - List configurable fields for this `Runnable`.
- `input_schema` - The type of input this `Runnable` accepts specified as a Pydantic model.
- `output_schema` -   Output schema.
  
          The type of output this `Runnable` produces specified as a Pydantic model.

**方法**:
##### `abatch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs `ainvoke` in parallel using `asyncio.gather`.
  
  The default implementation of `batch` works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `abatch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'AsyncIterator[tuple[int, Output | Exception]]'`
  Run `ainvoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A tuple of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `abulk_update_state(self, config: 'RunnableConfig', updates: 'Sequence[Sequence[StateUpdate]]') -> 'RunnableConfig'`
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'updates': 'collections.abc.Sequence[collections.abc.Sequence[langgraph.types.StateUpdate]]', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `aget_graph(self, config: 'RunnableConfig | None' = None, *, xray: 'int | bool' = False) -> 'DrawableGraph'`
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'xray': 'int | bool', 'return': "<class 'langchain_core.runnables.graph.Graph'>"}
##### `aget_state(self, config: 'RunnableConfig', *, subgraphs: 'bool' = False) -> 'StateSnapshot'`
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'subgraphs': "<class 'bool'>", 'return': "<class 'langgraph.types.StateSnapshot'>"}
##### `aget_state_history(self, config: 'RunnableConfig', *, filter: 'dict[str, Any] | None' = None, before: 'RunnableConfig | None' = None, limit: 'int | None' = None) -> 'AsyncIterator[StateSnapshot]'`
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'filter': 'dict[str, typing.Any] | None', 'before': 'langchain_core.runnables.config.RunnableConfig | None', 'limit': 'int | None', 'return': 'collections.abc.AsyncIterator[langgraph.types.StateSnapshot]'}
##### `ainvoke(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None) -> 'dict[str, Any] | Any'`
  Transform a single input into an output.
  
  Args:
      input: The input to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
  
  Returns:
      The output of the `Runnable`.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'return': 'dict[str, typing.Any] | typing.Any'}
##### `as_tool(self, args_schema: 'type[BaseModel] | None' = None, *, name: 'str | None' = None, description: 'str | None' = None, arg_types: 'dict[str, type] | None' = None) -> 'BaseTool'`
  .. beta::
     This API is in beta and may change in the future.
  
  Create a `BaseTool` from a `Runnable`.
  
  `as_tool` will instantiate a `BaseTool` with a name, description, and
  `args_schema` from a `Runnable`. Where possible, schemas are inferred
  from `runnable.get_input_schema`.
  
  Alternatively (e.g., if the `Runnable` takes a dict as input and the specific
  `dict` keys are not typed), the schema can be specified directly with
  `args_schema`.
  
  You can also pass `arg_types` to just specify the required arguments and their
  types.
  
  Args:
      args_schema: The schema for the tool.
      name: The name of the tool.
      description: The description of the tool.
      arg_types: A dictionary of argument names to types.
  
  Returns:
      A `BaseTool` instance.
  
  !!! example "`TypedDict` input"
  
      ```python
      from typing_extensions import TypedDict
      from langchain_core.runnables import RunnableLambda
  
  
      class Args(TypedDict):
          a: int
          b: list[int]
  
  
      def f(x: Args) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool()
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `args_schema`"
  
      ```python
      from typing import Any
      from pydantic import BaseModel, Field
      from langchain_core.runnables import RunnableLambda
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
      class FSchema(BaseModel):
          """Apply a function to an integer and list of integers."""
  
          a: int = Field(..., description="Integer")
          b: list[int] = Field(..., description="List of ints")
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(FSchema)
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `arg_types`"
  
      ```python
      from typing import Any
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(arg_types={"a": int, "b": list[int]})
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`str` input"
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: str) -> str:
          return x + "a"
  
  
      def g(x: str) -> str:
          return x + "z"
  
  
      runnable = RunnableLambda(f) | g
      as_tool = runnable.as_tool()
      as_tool.invoke("b")
      ```
##### `assign(self, **kwargs: 'Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any] | Mapping[str, Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any]]') -> 'RunnableSerializable[Any, Any]'`
  Assigns new fields to the `dict` output of this `Runnable`.
  
  ```python
  from langchain_core.language_models.fake import FakeStreamingListLLM
  from langchain_core.output_parsers import StrOutputParser
  from langchain_core.prompts import SystemMessagePromptTemplate
  from langchain_core.runnables import Runnable
  from operator import itemgetter
  
  prompt = (
      SystemMessagePromptTemplate.from_template("You are a nice assistant.")
      + "{question}"
  )
  model = FakeStreamingListLLM(responses=["foo-lish"])
  
  chain: Runnable = prompt | model | {"str": StrOutputParser()}
  
  chain_with_assign = chain.assign(hello=itemgetter("str") | model)
  
  print(chain_with_assign.input_schema.model_json_schema())
  # {'title': 'PromptInput', 'type': 'object', 'properties':
  {'question': {'title': 'Question', 'type': 'string'}}}
  print(chain_with_assign.output_schema.model_json_schema())
  # {'title': 'RunnableSequenceOutput', 'type': 'object', 'properties':
  {'str': {'title': 'Str',
  'type': 'string'}, 'hello': {'title': 'Hello', 'type': 'string'}}}
  ```
  
  Args:
      **kwargs: A mapping of keys to `Runnable` or `Runnable`-like objects
          that will be invoked with the entire output dict of this `Runnable`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'kwargs': 'typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any], collections.abc.Mapping[str, typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any]]]]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `astream(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, stream_mode: 'StreamMode | list[StreamMode] | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None, subgraphs: 'bool' = False) -> 'AsyncIterator[dict[str, Any] | Any]'`
  Default implementation of `astream`, which calls `ainvoke`.
  
  Subclasses must override this method if they support streaming output.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'stream_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], list[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']], NoneType]", 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'subgraphs': "<class 'bool'>", 'return': 'collections.abc.AsyncIterator[dict[str, typing.Any] | typing.Any]'}
##### `astream_events(self, input: 'Any', config: 'RunnableConfig | None' = None, *, version: "Literal['v1', 'v2']" = 'v2', include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[StreamEvent]'`
  Generate a stream of events.
  
  Use to create an iterator over `StreamEvent` that provide real-time information
  about the progress of the `Runnable`, including `StreamEvent` from intermediate
  results.
  
  A `StreamEvent` is a dictionary with the following schema:
  
  - `event`: Event names are of the format:
      `on_[runnable_type]_(start|stream|end)`.
  - `name`: The name of the `Runnable` that generated the event.
  - `run_id`: Randomly generated ID associated with the given execution of the
      `Runnable` that emitted the event. A child `Runnable` that gets invoked as
      part of the execution of a parent `Runnable` is assigned its own unique ID.
  - `parent_ids`: The IDs of the parent runnables that generated the event. The
      root `Runnable` will have an empty list. The order of the parent IDs is from
      the root to the immediate parent. Only available for v2 version of the API.
      The v1 version of the API will return an empty list.
  - `tags`: The tags of the `Runnable` that generated the event.
  - `metadata`: The metadata of the `Runnable` that generated the event.
  - `data`: The data associated with the event. The contents of this field
      depend on the type of event. See the table below for more details.
  
  Below is a table that illustrates some events that might be emitted by various
  chains. Metadata fields have been omitted from the table for brevity.
  Chain definitions have been included after the table.
  
  !!! note
      This reference table is for the v2 version of the schema.
  
  | event                  | name                 | chunk                               | input                                             | output                                              |
  | ---------------------- | -------------------- | ----------------------------------- | ------------------------------------------------- | --------------------------------------------------- |
  | `on_chat_model_start`  | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   |                                                     |
  | `on_chat_model_stream` | `'[model name]'`     | `AIMessageChunk(content="hello")`   |                                                   |                                                     |
  | `on_chat_model_end`    | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   | `AIMessageChunk(content="hello world")`             |
  | `on_llm_start`         | `'[model name]'`     |                                     | `{'input': 'hello'}`                              |                                                     |
  | `on_llm_stream`        | `'[model name]'`     | `'Hello' `                          |                                                   |                                                     |
  | `on_llm_end`           | `'[model name]'`     |                                     | `'Hello human!'`                                  |                                                     |
  | `on_chain_start`       | `'format_docs'`      |                                     |                                                   |                                                     |
  | `on_chain_stream`      | `'format_docs'`      | `'hello world!, goodbye world!'`    |                                                   |                                                     |
  | `on_chain_end`         | `'format_docs'`      |                                     | `[Document(...)]`                                 | `'hello world!, goodbye world!'`                    |
  | `on_tool_start`        | `'some_tool'`        |                                     | `{"x": 1, "y": "2"}`                              |                                                     |
  | `on_tool_end`          | `'some_tool'`        |                                     |                                                   | `{"x": 1, "y": "2"}`                                |
  | `on_retriever_start`   | `'[retriever name]'` |                                     | `{"query": "hello"}`                              |                                                     |
  | `on_retriever_end`     | `'[retriever name]'` |                                     | `{"query": "hello"}`                              | `[Document(...), ..]`                               |
  | `on_prompt_start`      | `'[template_name]'`  |                                     | `{"question": "hello"}`                           |                                                     |
  | `on_prompt_end`        | `'[template_name]'`  |                                     | `{"question": "hello"}`                           | `ChatPromptValue(messages: [SystemMessage, ...])`   |
  
  In addition to the standard events, users can also dispatch custom events (see example below).
  
  Custom events will be only be surfaced with in the v2 version of the API!
  
  A custom event has following format:
  
  | Attribute   | Type   | Description                                                                                               |
  | ----------- | ------ | --------------------------------------------------------------------------------------------------------- |
  | `name`      | `str`  | A user defined name for the event.                                                                        |
  | `data`      | `Any`  | The data associated with the event. This can be anything, though we suggest making it JSON serializable.  |
  
  Here are declarations associated with the standard events shown above:
  
  `format_docs`:
  
  ```python
  def format_docs(docs: list[Document]) -> str:
      '''Format the docs.'''
      return ", ".join([doc.page_content for doc in docs])
  
  
  format_docs = RunnableLambda(format_docs)
  ```
  
  `some_tool`:
  
  ```python
  @tool
  def some_tool(x: int, y: str) -> dict:
      '''Some_tool.'''
      return {"x": x, "y": y}
  ```
  
  `prompt`:
  
  ```python
  template = ChatPromptTemplate.from_messages(
      [
          ("system", "You are Cat Agent 007"),
          ("human", "{question}"),
      ]
  ).with_config({"run_name": "my_template", "tags": ["my_template"]})
  ```
  
  !!! example
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      async def reverse(s: str) -> str:
          return s[::-1]
  
  
      chain = RunnableLambda(func=reverse)
  
      events = [
          event async for event in chain.astream_events("hello", version="v2")
      ]
  
      # Will produce the following events
      # (run_id, and parent_ids has been omitted for brevity):
      [
          {
              "data": {"input": "hello"},
              "event": "on_chain_start",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"chunk": "olleh"},
              "event": "on_chain_stream",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"output": "olleh"},
              "event": "on_chain_end",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
      ]
      ```
  
  ```python title="Dispatch custom event"
  from langchain_core.callbacks.manager import (
      adispatch_custom_event,
  )
  from langchain_core.runnables import RunnableLambda, RunnableConfig
  import asyncio
  
  
  async def slow_thing(some_input: str, config: RunnableConfig) -> str:
      """Do something that takes a long time."""
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 1 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 2 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      return "Done"
  
  slow_thing = RunnableLambda(slow_thing)
  
  async for event in slow_thing.astream_events("some_input", version="v2"):
      print(event)
  ```
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      version: The version of the schema to use, either `'v2'` or `'v1'`.
  
          Users should use `'v2'`.
  
          `'v1'` is for backwards compatibility and will be deprecated
          in `0.4.0`.
  
          No default will be assigned until the API is stabilized.
          custom events will only be surfaced in `'v2'`.
      include_names: Only include events from `Runnable` objects with matching names.
      include_types: Only include events from `Runnable` objects with matching types.
      include_tags: Only include events from `Runnable` objects with matching tags.
      exclude_names: Exclude events from `Runnable` objects with matching names.
      exclude_types: Exclude events from `Runnable` objects with matching types.
      exclude_tags: Exclude events from `Runnable` objects with matching tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
          These will be passed to `astream_log` as this implementation
          of `astream_events` is built on top of `astream_log`.
  
  Yields:
      An async stream of `StreamEvent`.
  
  Raises:
      NotImplementedError: If the version is not `'v1'` or `'v2'`.
##### `astream_log(self, input: 'Any', config: 'RunnableConfig | None' = None, *, diff: 'bool' = True, with_streamed_output_list: 'bool' = True, include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[RunLogPatch] | AsyncIterator[RunLog]'`
  Stream all output from a `Runnable`, as reported to the callback system.
  
  This includes all inner runs of LLMs, Retrievers, Tools, etc.
  
  Output is streamed as Log objects, which include a list of
  Jsonpatch ops that describe how the state of the run has changed in each
  step, and the final state of the run.
  
  The Jsonpatch ops can be applied in order to construct state.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      diff: Whether to yield diffs between each step or the current state.
      with_streamed_output_list: Whether to yield the `streamed_output` list.
      include_names: Only include logs with these names.
      include_types: Only include logs with these types.
      include_tags: Only include logs with these tags.
      exclude_names: Exclude logs with these names.
      exclude_types: Exclude logs with these types.
      exclude_tags: Exclude logs with these tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A `RunLogPatch` or `RunLog` object.
##### `atransform(self, input: 'AsyncIterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'AsyncIterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of atransform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An async iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.AsyncIterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[+Output]'}
##### `aupdate_state(self, config: 'RunnableConfig', values: 'dict[str, Any] | Any | None', as_node: 'str | None' = None) -> 'RunnableConfig'`
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'values': 'dict[str, typing.Any] | typing.Any | None', 'as_node': 'str | None', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `batch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs invoke in parallel using a thread pool executor.
  
  The default implementation of batch works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`. The config supports
          standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work
          to do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `batch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'Iterator[tuple[int, Output | Exception]]'`
  Run `invoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      Tuples of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `bind(self, **kwargs: 'Any') -> 'Runnable[Input, Output]'`
  Bind arguments to a `Runnable`, returning a new `Runnable`.
  
  Useful when a `Runnable` in a chain requires an argument that is not
  in the output of the previous `Runnable` or included in the user input.
  
  Args:
      **kwargs: The arguments to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the arguments bound.
  
  Example:
      ```python
      from langchain_ollama import ChatOllama
      from langchain_core.output_parsers import StrOutputParser
  
      model = ChatOllama(model="llama3.1")
  
      # Without bind
      chain = model | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two three four five.'
  
      # With bind
      chain = model.bind(stop=["three"]) | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two'
      ```
*类型提示*: {'kwargs': 'typing.Any', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}
##### `bulk_update_state(self, config: 'RunnableConfig', updates: 'Sequence[Sequence[StateUpdate]]') -> 'RunnableConfig'`
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'updates': 'collections.abc.Sequence[collections.abc.Sequence[langgraph.types.StateUpdate]]', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `config_schema(self, *, include: 'Sequence[str] | None' = None) -> 'type[BaseModel]'`
  The type of config this `Runnable` accepts specified as a Pydantic model.
  
  To mark a field as configurable, see the `configurable_fields`
  and `configurable_alternatives` methods.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A Pydantic model that can be used to validate config.
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_config_jsonschema(self, *, include: 'Sequence[str] | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the config of the `Runnable`.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A JSON schema that represents the config of the `Runnable`.
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'dict[str, typing.Any]'}
##### `get_graph(self, config: 'RunnableConfig | None' = None, *, xray: 'int | bool' = False) -> 'DrawableGraph'`
Return a graph representation of this `Runnable`.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'xray': 'int | bool', 'return': "<class 'langchain_core.runnables.graph.Graph'>"}
##### `get_input_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the input to the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the input to the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_input_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_input_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate input to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic input schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an input schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate input.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_name(self, suffix: 'str | None' = None, *, name: 'str | None' = None) -> 'str'`
  Get the name of the `Runnable`.
  
  Args:
      suffix: An optional suffix to append to the name.
      name: An optional name to use instead of the `Runnable`'s name.
  
  Returns:
      The name of the `Runnable`.
*类型提示*: {'suffix': 'str | None', 'name': 'str | None', 'return': "<class 'str'>"}
##### `get_output_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the output of the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the output of the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_output_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_output_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate output to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic output schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an output schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate output.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_prompts(self, config: 'RunnableConfig | None' = None) -> 'list[BasePromptTemplate]'`
Return a list of prompts used by this `Runnable`.
##### `get_state(self, config: 'RunnableConfig', *, subgraphs: 'bool' = False) -> 'StateSnapshot'`
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'subgraphs': "<class 'bool'>", 'return': "<class 'langgraph.types.StateSnapshot'>"}
##### `get_state_history(self, config: 'RunnableConfig', *, filter: 'dict[str, Any] | None' = None, before: 'RunnableConfig | None' = None, limit: 'int | None' = None) -> 'Iterator[StateSnapshot]'`
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'filter': 'dict[str, typing.Any] | None', 'before': 'langchain_core.runnables.config.RunnableConfig | None', 'limit': 'int | None', 'return': 'collections.abc.Iterator[langgraph.types.StateSnapshot]'}
##### `invoke(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None) -> 'dict[str, Any] | Any'`
  Transform a single input into an output.
  
  Args:
      input: The input to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
  
  Returns:
      The output of the `Runnable`.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'return': 'dict[str, typing.Any] | typing.Any'}
##### `map(self) -> 'Runnable[list[Input], list[Output]]'`
  Return a new `Runnable` that maps a list of inputs to a list of outputs.
  
  Calls `invoke` with each input.
  
  Returns:
      A new `Runnable` that maps a list of inputs to a list of outputs.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def _lambda(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(_lambda)
      print(runnable.map().invoke([1, 2, 3]))  # [2, 3, 4]
      ```
*类型提示*: {'return': 'langchain_core.runnables.base.Runnable[list[-Input], list[+Output]]'}
##### `pick(self, keys: 'str | list[str]') -> 'RunnableSerializable[Any, Any]'`
  Pick keys from the output `dict` of this `Runnable`.
  
  !!! example "Pick a single key"
  
      ```python
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
      chain = RunnableMap(str=as_str, json=as_json)
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3]}
  
      json_only_chain = chain.pick("json")
      json_only_chain.invoke("[1, 2, 3]")
      # -> [1, 2, 3]
      ```
  
  !!! example "Pick a list of keys"
  
      ```python
      from typing import Any
  
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
  
  
      def as_bytes(x: Any) -> bytes:
          return bytes(x, "utf-8")
  
  
      chain = RunnableMap(
          str=as_str, json=as_json, bytes=RunnableLambda(as_bytes)
      )
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
  
      json_and_bytes_chain = chain.pick(["json", "bytes"])
      json_and_bytes_chain.invoke("[1, 2, 3]")
      # -> {"json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
      ```
  
  Args:
      keys: A key or list of keys to pick from the output dict.
  
  Returns:
      a new `Runnable`.
*类型提示*: {'keys': 'str | list[str]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `pipe(self, *others: 'Runnable[Any, Other] | Callable[[Any], Other]', name: 'str | None' = None) -> 'RunnableSerializable[Input, Other]'`
  Pipe `Runnable` objects.
  
  Compose this `Runnable` with `Runnable`-like objects to make a
  `RunnableSequence`.
  
  Equivalent to `RunnableSequence(self, *others)` or `self | others[0] | ...`
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      def mul_two(x: int) -> int:
          return x * 2
  
  
      runnable_1 = RunnableLambda(add_one)
      runnable_2 = RunnableLambda(mul_two)
      sequence = runnable_1.pipe(runnable_2)
      # Or equivalently:
      # sequence = runnable_1 | runnable_2
      # sequence = RunnableSequence(first=runnable_1, last=runnable_2)
      sequence.invoke(1)
      await sequence.ainvoke(1)
      # -> 4
  
      sequence.batch([1, 2, 3])
      await sequence.abatch([1, 2, 3])
      # -> [4, 6, 8]
      ```
  
  Args:
      *others: Other `Runnable` or `Runnable`-like objects to compose
      name: An optional name for the resulting `RunnableSequence`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'others': 'typing.Union[langchain_core.runnables.base.Runnable[typing.Any, ~Other], collections.abc.Callable[[typing.Any], ~Other]]', 'name': 'str | None', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[TypeVar, TypeVar]'>"}
##### `stream(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, stream_mode: 'StreamMode | list[StreamMode] | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None, subgraphs: 'bool' = False) -> 'Iterator[dict[str, Any] | Any]'`
  Default implementation of `stream`, which calls `invoke`.
  
  Subclasses must override this method if they support streaming output.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'stream_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], list[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']], NoneType]", 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'subgraphs': "<class 'bool'>", 'return': 'collections.abc.Iterator[dict[str, typing.Any] | typing.Any]'}
##### `transform(self, input: 'Iterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'Iterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of transform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.Iterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[+Output]'}
##### `update_state(self, config: 'RunnableConfig', values: 'dict[str, Any] | Any | None', as_node: 'str | None' = None) -> 'RunnableConfig'`
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'values': 'dict[str, typing.Any] | typing.Any | None', 'as_node': 'str | None', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `with_alisteners(self, *, on_start: 'AsyncListener | None' = None, on_end: 'AsyncListener | None' = None, on_error: 'AsyncListener | None' = None) -> 'Runnable[Input, Output]'`
  Bind async lifecycle listeners to a `Runnable`.
  
  Returns a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called asynchronously before the `Runnable` starts running,
          with the `Run` object.
      on_end: Called asynchronously after the `Runnable` finishes running,
          with the `Run` object.
      on_error: Called asynchronously if the `Runnable` throws an error,
          with the `Run` object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda, Runnable
      from datetime import datetime, timezone
      import time
      import asyncio
  
  
      def format_t(timestamp: float) -> str:
          return datetime.fromtimestamp(timestamp, tz=timezone.utc).isoformat()
  
  
      async def test_runnable(time_to_sleep: int):
          print(f"Runnable[{time_to_sleep}s]: starts at {format_t(time.time())}")
          await asyncio.sleep(time_to_sleep)
          print(f"Runnable[{time_to_sleep}s]: ends at {format_t(time.time())}")
  
  
      async def fn_start(run_obj: Runnable):
          print(f"on start callback starts at {format_t(time.time())}")
          await asyncio.sleep(3)
          print(f"on start callback ends at {format_t(time.time())}")
  
  
      async def fn_end(run_obj: Runnable):
          print(f"on end callback starts at {format_t(time.time())}")
          await asyncio.sleep(2)
          print(f"on end callback ends at {format_t(time.time())}")
  
  
      runnable = RunnableLambda(test_runnable).with_alisteners(
          on_start=fn_start, on_end=fn_end
      )
  
  
      async def concurrent_runs():
          await asyncio.gather(runnable.ainvoke(2), runnable.ainvoke(3))
  
  
      asyncio.run(concurrent_runs())
      # Result:
      # on start callback starts at 2025-03-01T07:05:22.875378+00:00
      # on start callback starts at 2025-03-01T07:05:22.875495+00:00
      # on start callback ends at 2025-03-01T07:05:25.878862+00:00
      # on start callback ends at 2025-03-01T07:05:25.878947+00:00
      # Runnable[2s]: starts at 2025-03-01T07:05:25.879392+00:00
      # Runnable[3s]: starts at 2025-03-01T07:05:25.879804+00:00
      # Runnable[2s]: ends at 2025-03-01T07:05:27.881998+00:00
      # on end callback starts at 2025-03-01T07:05:27.882360+00:00
      # Runnable[3s]: ends at 2025-03-01T07:05:28.881737+00:00
      # on end callback starts at 2025-03-01T07:05:28.882428+00:00
      # on end callback ends at 2025-03-01T07:05:29.883893+00:00
      # on end callback ends at 2025-03-01T07:05:30.884831+00:00
      ```
##### `with_config(self, config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Self'`
  Bind config to a `Runnable`, returning a new `Runnable`.
  
  Args:
      config: The config to bind to the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A new `Runnable` with the config bound.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'typing.Self'}
##### `with_fallbacks(self, fallbacks: 'Sequence[Runnable[Input, Output]]', *, exceptions_to_handle: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), exception_key: 'str | None' = None) -> 'RunnableWithFallbacksT[Input, Output]'`
  Add fallbacks to a `Runnable`, returning a new `Runnable`.
  
  The new `Runnable` will try the original `Runnable`, and then each fallback
  in order, upon failures.
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
  
  Example:
      ```python
      from typing import Iterator
  
      from langchain_core.runnables import RunnableGenerator
  
  
      def _generate_immediate_error(input: Iterator) -> Iterator[str]:
          raise ValueError()
          yield ""
  
  
      def _generate(input: Iterator) -> Iterator[str]:
          yield from "foo bar"
  
  
      runnable = RunnableGenerator(_generate_immediate_error).with_fallbacks(
          [RunnableGenerator(_generate)]
      )
      print("".join(runnable.stream({})))  # foo bar
      ```
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
##### `with_listeners(self, *, on_start: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_end: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_error: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None) -> 'Runnable[Input, Output]'`
  Bind lifecycle listeners to a `Runnable`, returning a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called before the `Runnable` starts running, with the `Run`
          object.
      on_end: Called after the `Runnable` finishes running, with the `Run`
          object.
      on_error: Called if the `Runnable` throws an error, with the `Run`
          object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
      from langchain_core.tracers.schemas import Run
  
      import time
  
  
      def test_runnable(time_to_sleep: int):
          time.sleep(time_to_sleep)
  
  
      def fn_start(run_obj: Run):
          print("start_time:", run_obj.start_time)
  
  
      def fn_end(run_obj: Run):
          print("end_time:", run_obj.end_time)
  
  
      chain = RunnableLambda(test_runnable).with_listeners(
          on_start=fn_start, on_end=fn_end
      )
      chain.invoke(2)
      ```
##### `with_retry(self, *, retry_if_exception_type: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), wait_exponential_jitter: 'bool' = True, exponential_jitter_params: 'ExponentialJitterParams | None' = None, stop_after_attempt: 'int' = 3) -> 'Runnable[Input, Output]'`
  Create a new `Runnable` that retries the original `Runnable` on exceptions.
  
  Args:
      retry_if_exception_type: A tuple of exception types to retry on.
      wait_exponential_jitter: Whether to add jitter to the wait
          time between retries.
      stop_after_attempt: The maximum number of attempts to make before
          giving up.
      exponential_jitter_params: Parameters for
          `tenacity.wait_exponential_jitter`. Namely: `initial`, `max`,
          `exp_base`, and `jitter` (all `float` values).
  
  Returns:
      A new `Runnable` that retries the original `Runnable` on exceptions.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
      count = 0
  
  
      def _lambda(x: int) -> None:
          global count
          count = count + 1
          if x == 1:
              raise ValueError("x is 1")
          else:
              pass
  
  
      runnable = RunnableLambda(_lambda)
      try:
          runnable.with_retry(
              stop_after_attempt=2,
              retry_if_exception_type=(ValueError,),
          ).invoke(1)
      except ValueError:
          pass
  
      assert count == 2
      ```
##### `with_types(self, *, input_type: 'type[Input] | None' = None, output_type: 'type[Output] | None' = None) -> 'Runnable[Input, Output]'`
  Bind input and output types to a `Runnable`, returning a new `Runnable`.
  
  Args:
      input_type: The input type to bind to the `Runnable`.
      output_type: The output type to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the types bound.
*类型提示*: {'input_type': 'type[-Input] | None', 'output_type': 'type[+Output] | None', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}

######## 类: `StreamProtocol`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/protocol.py`

**属性**:
- `modes`: member_descriptor


## 类
###### 类: `NodeBuilder`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/main.py`

**方法**:
##### `add_cache_policy(self, policy: 'CachePolicy') -> 'Self'`
Adds cache policies to the node.
*类型提示*: {'policy': "<class 'langgraph.types.CachePolicy'>", 'return': 'typing.Self'}
##### `add_retry_policies(self, *policies: 'RetryPolicy') -> 'Self'`
Adds retry policies to the node.
*类型提示*: {'policies': "<class 'langgraph.types.RetryPolicy'>", 'return': 'typing.Self'}
##### `build(self) -> 'PregelNode'`
Builds the node.
*类型提示*: {'return': "<class 'langgraph.pregel._read.PregelNode'>"}
##### `do(self, node: 'RunnableLike') -> 'Self'`
Adds the specified node.
*类型提示*: {'node': 'typing.Union[langchain_core.runnables.base.Runnable[-Input, +Output], collections.abc.Callable[[-Input], +Output], collections.abc.Callable[[-Input], collections.abc.Awaitable[+Output]], collections.abc.Callable[[collections.abc.Iterator[-Input]], collections.abc.Iterator[+Output]], collections.abc.Callable[[collections.abc.AsyncIterator[-Input]], collections.abc.AsyncIterator[+Output]], langchain_core.runnables.base._RunnableCallableSync[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsync[-Input, +Output], langchain_core.runnables.base._RunnableCallableIterator[-Input, +Output], langchain_core.runnables.base._RunnableCallableAsyncIterator[-Input, +Output], collections.abc.Mapping[str, typing.Any], langgraph._internal._runnable._RunnableWithWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithStore[-Input, +Output], langgraph._internal._runnable._RunnableWithWriterStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriter[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigStore[-Input, +Output], langgraph._internal._runnable._RunnableWithConfigWriterStore[-Input, +Output]]', 'return': 'typing.Self'}
##### `meta(self, *tags: 'str', **metadata: 'Any') -> 'Self'`
Add tags or metadata to the node.
*类型提示*: {'tags': "<class 'str'>", 'metadata': 'typing.Any', 'return': 'typing.Self'}
##### `read_from(self, *channels: 'str') -> 'Self'`
Adds the specified channels to read from, without subscribing to them.
*类型提示*: {'channels': "<class 'str'>", 'return': 'typing.Self'}
##### `subscribe_only(self, channel: 'str') -> 'Self'`
Subscribe to a single channel.
*类型提示*: {'channel': "<class 'str'>", 'return': 'typing.Self'}
##### `subscribe_to(self, *channels: 'str', read: 'bool' = True) -> 'Self'`
  Add channels to subscribe to.
  
  Node will be invoked when any of these channels are updated, with a dict of the
  channel values as input.
  
  Args:
      channels: Channel name(s) to subscribe to
      read: If `True`, the channels will be included in the input to the node.
          Otherwise, they will trigger the node without being sent in input.
  
  Returns:
      Self for chaining
*类型提示*: {'channels': "<class 'str'>", 'read': "<class 'bool'>", 'return': 'typing.Self'}
##### `write_to(self, *channels: 'str | ChannelWriteEntry', **kwargs: '_WriteValue') -> 'Self'`
  Add channel writes.
  
  Args:
      *channels: Channel names to write to.
      **kwargs: Channel name and value mappings.
  
  Returns:
      Self for chaining
*类型提示*: {'channels': 'str | langgraph.pregel._write.ChannelWriteEntry', 'kwargs': 'collections.abc.Callable[[-Input], +Output] | typing.Any', 'return': 'typing.Self'}

###### 类: `Pregel`(PregelProtocol, Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/pregel/main.py`

**描述**:
  Pregel manages the runtime behavior for LangGraph applications.
  
  ## Overview
  
  Pregel combines [**actors**](https://en.wikipedia.org/wiki/Actor_model)
  and **channels** into a single application.
  **Actors** read data from channels and write data to channels.
  Pregel organizes the execution of the application into multiple steps,
  following the **Pregel Algorithm**/**Bulk Synchronous Parallel** model.
  
  Each step consists of three phases:
  
  - **Plan**: Determine which **actors** to execute in this step. For example,
      in the first step, select the **actors** that subscribe to the special
      **input** channels; in subsequent steps,
      select the **actors** that subscribe to channels updated in the previous step.
  - **Execution**: Execute all selected **actors** in parallel,
      until all complete, or one fails, or a timeout is reached. During this
      phase, channel updates are invisible to actors until the next step.
  - **Update**: Update the channels with the values written by the **actors**
      in this step.
  
  Repeat until no **actors** are selected for execution, or a maximum number of
  steps is reached.
  
  ## Actors
  
  An **actor** is a `PregelNode`.
  It subscribes to channels, reads data from them, and writes data to them.
  It can be thought of as an **actor** in the Pregel algorithm.
  `PregelNodes` implement LangChain's
  Runnable interface.
  
  ## Channels
  
  Channels are used to communicate between actors (`PregelNodes`).
  Each channel has a value type, an update type, and an update function – which
  takes a sequence of updates and
  modifies the stored value. Channels can be used to send data from one chain to
  another, or to send data from a chain to itself in a future step. LangGraph
  provides a number of built-in channels:
  
  ### Basic channels: LastValue and Topic
  
  - `LastValue`: The default channel, stores the last value sent to the channel,
     useful for input and output values, or for sending data from one step to the next
  - `Topic`: A configurable PubSub Topic, useful for sending multiple values
     between *actors*, or for accumulating output. Can be configured to deduplicate
     values, and/or to accumulate values over the course of multiple steps.
  
  ### Advanced channels: Context and BinaryOperatorAggregate
  
  - `Context`: exposes the value of a context manager, managing its lifecycle.
      Useful for accessing external resources that require setup and/or teardown. e.g.
      `client = Context(httpx.Client)`
  - `BinaryOperatorAggregate`: stores a persistent value, updated by applying
      a binary operator to the current value and each update
      sent to the channel, useful for computing aggregates over multiple steps. e.g.
      `total = BinaryOperatorAggregate(int, operator.add)`
  
  ## Examples
  
  Most users will interact with Pregel via a
  [StateGraph (Graph API)][langgraph.graph.StateGraph] or via an
  [entrypoint (Functional API)][langgraph.func.entrypoint].
  
  However, for **advanced** use cases, Pregel can be used directly. If you're
  not sure whether you need to use Pregel directly, then the answer is probably no
  - you should use the Graph API or Functional API instead. These are higher-level
  interfaces that will compile down to Pregel under the hood.
  
  Here are some examples to give you a sense of how it works:
  
  Example: Single node application
      ```python
      from langgraph.channels import EphemeralValue
      from langgraph.pregel import Pregel, NodeBuilder
  
      node1 = (
          NodeBuilder().subscribe_only("a")
          .do(lambda x: x + x)
          .write_to("b")
      )
  
      app = Pregel(
          nodes={"node1": node1},
          channels={
              "a": EphemeralValue(str),
              "b": EphemeralValue(str),
          },
          input_channels=["a"],
          output_channels=["b"],
      )
  
      app.invoke({"a": "foo"})
      ```
  
      ```con
      {'b': 'foofoo'}
      ```
  
  Example: Using multiple nodes and multiple output channels
      ```python
      from langgraph.channels import LastValue, EphemeralValue
      from langgraph.pregel import Pregel, NodeBuilder
  
      node1 = (
          NodeBuilder().subscribe_only("a")
          .do(lambda x: x + x)
          .write_to("b")
      )
  
      node2 = (
          NodeBuilder().subscribe_to("b")
          .do(lambda x: x["b"] + x["b"])
          .write_to("c")
      )
  
  
      app = Pregel(
          nodes={"node1": node1, "node2": node2},
          channels={
              "a": EphemeralValue(str),
              "b": LastValue(str),
              "c": EphemeralValue(str),
          },
          input_channels=["a"],
          output_channels=["b", "c"],
      )
  
      app.invoke({"a": "foo"})
      ```
  
      ```con
      {'b': 'foofoo', 'c': 'foofoofoofoo'}
      ```
  
  Example: Using a Topic channel
      ```python
      from langgraph.channels import LastValue, EphemeralValue, Topic
      from langgraph.pregel import Pregel, NodeBuilder
  
      node1 = (
          NodeBuilder().subscribe_only("a")
          .do(lambda x: x + x)
          .write_to("b", "c")
      )
  
      node2 = (
          NodeBuilder().subscribe_only("b")
          .do(lambda x: x + x)
          .write_to("c")
      )
  
  
      app = Pregel(
          nodes={"node1": node1, "node2": node2},
          channels={
              "a": EphemeralValue(str),
              "b": EphemeralValue(str),
              "c": Topic(str, accumulate=True),
          },
          input_channels=["a"],
          output_channels=["c"],
      )
  
      app.invoke({"a": "foo"})
      ```
  
      ```pycon
      {"c": ["foofoo", "foofoofoofoo"]}
      ```
  
  Example: Using a `BinaryOperatorAggregate` channel
      ```python
      from langgraph.channels import EphemeralValue, BinaryOperatorAggregate
      from langgraph.pregel import Pregel, NodeBuilder
  
  
      node1 = (
          NodeBuilder().subscribe_only("a")
          .do(lambda x: x + x)
          .write_to("b", "c")
      )
  
      node2 = (
          NodeBuilder().subscribe_only("b")
          .do(lambda x: x + x)
          .write_to("c")
      )
  
  
      def reducer(current, update):
          if current:
              return current + " | " + update
          else:
              return update
  
  
      app = Pregel(
          nodes={"node1": node1, "node2": node2},
          channels={
              "a": EphemeralValue(str),
              "b": EphemeralValue(str),
              "c": BinaryOperatorAggregate(str, operator=reducer),
          },
          input_channels=["a"],
          output_channels=["c"],
      )
  
      app.invoke({"a": "foo"})
      ```
  
      ```con
      {'c': 'foofoo | foofoofoofoo'}
      ```
  
  Example: Introducing a cycle
      This example demonstrates how to introduce a cycle in the graph, by having
      a chain write to a channel it subscribes to.
  
      Execution will continue until a `None` value is written to the channel.
  
      ```python
      from langgraph.channels import EphemeralValue
      from langgraph.pregel import Pregel, NodeBuilder, ChannelWriteEntry
  
      example_node = (
          NodeBuilder()
          .subscribe_only("value")
          .do(lambda x: x + x if len(x) < 10 else None)
          .write_to(ChannelWriteEntry(channel="value", skip_none=True))
      )
  
      app = Pregel(
          nodes={"example_node": example_node},
          channels={
              "value": EphemeralValue(str),
          },
          input_channels=["value"],
          output_channels=["value"],
      )
  
      app.invoke({"value": "a"})
      ```
  
      ```con
      {'value': 'aaaaaaaaaaaaaaaa'}
      ```

**属性**:
- `cache`: NoneType
- `cache_policy`: NoneType
- `checkpointer`: NoneType
- `config`: NoneType
- `context_schema`: NoneType
- `name`: str
- `retry_policy`: tuple
- `step_timeout`: NoneType
- `store`: NoneType
- `stream_channels`: NoneType
- `stream_eager`: bool
- `stream_mode`: str

**特性 (Properties)**:
- `InputType`
- `OutputType`
- `config_specs` - List configurable fields for this `Runnable`.
- `input_schema` - The type of input this `Runnable` accepts specified as a Pydantic model.
- `output_schema` -   Output schema.
  
          The type of output this `Runnable` produces specified as a Pydantic model.
- `stream_channels_asis`
- `stream_channels_list`

**方法**:
##### `abatch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs `ainvoke` in parallel using `asyncio.gather`.
  
  The default implementation of `batch` works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `abatch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'AsyncIterator[tuple[int, Output | Exception]]'`
  Run `ainvoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A tuple of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `abulk_update_state(self, config: 'RunnableConfig', supersteps: 'Sequence[Sequence[StateUpdate]]') -> 'RunnableConfig'`
  Asynchronously apply updates to the graph state in bulk. Requires a checkpointer to be set.
  
  Args:
      config: The config to apply the updates to.
      supersteps: A list of supersteps, each including a list of updates to apply sequentially to a graph state.
  
          Each update is a tuple of the form `(values, as_node, task_id)` where `task_id` is optional.
  
  Raises:
      ValueError: If no checkpointer is set or no updates are provided.
      InvalidUpdateError: If an invalid update is provided.
  
  Returns:
      RunnableConfig: The updated config.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'supersteps': 'collections.abc.Sequence[collections.abc.Sequence[langgraph.types.StateUpdate]]', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `aclear_cache(self, nodes: 'Sequence[str] | None' = None) -> 'None'`
Asynchronously clear the cache for the given nodes.
*类型提示*: {'nodes': 'collections.abc.Sequence[str] | None', 'return': "<class 'NoneType'>"}
##### `aget_graph(self, config: 'RunnableConfig | None' = None, *, xray: 'int | bool' = False) -> 'Graph'`
Return a drawable representation of the computation graph.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'xray': 'int | bool', 'return': "<class 'langchain_core.runnables.graph.Graph'>"}
##### `aget_state(self, config: 'RunnableConfig', *, subgraphs: 'bool' = False) -> 'StateSnapshot'`
Get the current state of the graph.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'subgraphs': "<class 'bool'>", 'return': "<class 'langgraph.types.StateSnapshot'>"}
##### `aget_state_history(self, config: 'RunnableConfig', *, filter: 'dict[str, Any] | None' = None, before: 'RunnableConfig | None' = None, limit: 'int | None' = None) -> 'AsyncIterator[StateSnapshot]'`
Asynchronously get the history of the state of the graph.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'filter': 'dict[str, typing.Any] | None', 'before': 'langchain_core.runnables.config.RunnableConfig | None', 'limit': 'int | None', 'return': 'collections.abc.AsyncIterator[langgraph.types.StateSnapshot]'}
##### `aget_subgraphs(self, *, namespace: 'str | None' = None, recurse: 'bool' = False) -> 'AsyncIterator[tuple[str, PregelProtocol]]'`
  Get the subgraphs of the graph.
  
  Args:
      namespace: The namespace to filter the subgraphs by.
      recurse: Whether to recurse into the subgraphs.
          If `False`, only the immediate subgraphs will be returned.
  
  Returns:
      An iterator of the `(namespace, subgraph)` pairs.
*类型提示*: {'namespace': 'str | None', 'recurse': "<class 'bool'>", 'return': 'collections.abc.AsyncIterator[tuple[str, langgraph.pregel.protocol.PregelProtocol]]'}
##### `ainvoke(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, stream_mode: 'StreamMode' = 'values', print_mode: 'StreamMode | Sequence[StreamMode]' = (), output_keys: 'str | Sequence[str] | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None, durability: 'Durability | None' = None, **kwargs: 'Any') -> 'dict[str, Any] | Any'`
  Asynchronously run the graph with a single input and config.
  
  Args:
      input: The input data for the graph. It can be a dictionary or any other type.
      config: The configuration for the graph run.
      context: The static context to use for the run.
          !!! version-added "Added in version 0.6.0"
      stream_mode: The stream mode for the graph run.
      print_mode: Accepts the same values as `stream_mode`, but only prints the output to the console, for debugging purposes.
  
          Does not affect the output of the graph in any way.
      output_keys: The output keys to retrieve from the graph run.
      interrupt_before: The nodes to interrupt the graph run before.
      interrupt_after: The nodes to interrupt the graph run after.
      durability: The durability mode for the graph execution, defaults to `"async"`.
  
          Options are:
  
          - `"sync"`: Changes are persisted synchronously before the next step starts.
          - `"async"`: Changes are persisted asynchronously while the next step executes.
          - `"exit"`: Changes are persisted only when the graph exits.
      **kwargs: Additional keyword arguments to pass to the graph run.
  
  Returns:
      The output of the graph run. If `stream_mode` is `"values"`, it returns the latest output.
      If `stream_mode` is not `"values"`, it returns a list of output chunks.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'stream_mode': "typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']", 'print_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']]]", 'output_keys': 'str | collections.abc.Sequence[str] | None', 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'durability': "typing.Optional[typing.Literal['sync', 'async', 'exit']]", 'kwargs': 'typing.Any', 'return': 'dict[str, typing.Any] | typing.Any'}
##### `as_tool(self, args_schema: 'type[BaseModel] | None' = None, *, name: 'str | None' = None, description: 'str | None' = None, arg_types: 'dict[str, type] | None' = None) -> 'BaseTool'`
  .. beta::
     This API is in beta and may change in the future.
  
  Create a `BaseTool` from a `Runnable`.
  
  `as_tool` will instantiate a `BaseTool` with a name, description, and
  `args_schema` from a `Runnable`. Where possible, schemas are inferred
  from `runnable.get_input_schema`.
  
  Alternatively (e.g., if the `Runnable` takes a dict as input and the specific
  `dict` keys are not typed), the schema can be specified directly with
  `args_schema`.
  
  You can also pass `arg_types` to just specify the required arguments and their
  types.
  
  Args:
      args_schema: The schema for the tool.
      name: The name of the tool.
      description: The description of the tool.
      arg_types: A dictionary of argument names to types.
  
  Returns:
      A `BaseTool` instance.
  
  !!! example "`TypedDict` input"
  
      ```python
      from typing_extensions import TypedDict
      from langchain_core.runnables import RunnableLambda
  
  
      class Args(TypedDict):
          a: int
          b: list[int]
  
  
      def f(x: Args) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool()
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `args_schema`"
  
      ```python
      from typing import Any
      from pydantic import BaseModel, Field
      from langchain_core.runnables import RunnableLambda
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
      class FSchema(BaseModel):
          """Apply a function to an integer and list of integers."""
  
          a: int = Field(..., description="Integer")
          b: list[int] = Field(..., description="List of ints")
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(FSchema)
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`dict` input, specifying schema via `arg_types`"
  
      ```python
      from typing import Any
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: dict[str, Any]) -> str:
          return str(x["a"] * max(x["b"]))
  
  
      runnable = RunnableLambda(f)
      as_tool = runnable.as_tool(arg_types={"a": int, "b": list[int]})
      as_tool.invoke({"a": 3, "b": [1, 2]})
      ```
  
  !!! example "`str` input"
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def f(x: str) -> str:
          return x + "a"
  
  
      def g(x: str) -> str:
          return x + "z"
  
  
      runnable = RunnableLambda(f) | g
      as_tool = runnable.as_tool()
      as_tool.invoke("b")
      ```
##### `assign(self, **kwargs: 'Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any] | Mapping[str, Runnable[dict[str, Any], Any] | Callable[[dict[str, Any]], Any]]') -> 'RunnableSerializable[Any, Any]'`
  Assigns new fields to the `dict` output of this `Runnable`.
  
  ```python
  from langchain_core.language_models.fake import FakeStreamingListLLM
  from langchain_core.output_parsers import StrOutputParser
  from langchain_core.prompts import SystemMessagePromptTemplate
  from langchain_core.runnables import Runnable
  from operator import itemgetter
  
  prompt = (
      SystemMessagePromptTemplate.from_template("You are a nice assistant.")
      + "{question}"
  )
  model = FakeStreamingListLLM(responses=["foo-lish"])
  
  chain: Runnable = prompt | model | {"str": StrOutputParser()}
  
  chain_with_assign = chain.assign(hello=itemgetter("str") | model)
  
  print(chain_with_assign.input_schema.model_json_schema())
  # {'title': 'PromptInput', 'type': 'object', 'properties':
  {'question': {'title': 'Question', 'type': 'string'}}}
  print(chain_with_assign.output_schema.model_json_schema())
  # {'title': 'RunnableSequenceOutput', 'type': 'object', 'properties':
  {'str': {'title': 'Str',
  'type': 'string'}, 'hello': {'title': 'Hello', 'type': 'string'}}}
  ```
  
  Args:
      **kwargs: A mapping of keys to `Runnable` or `Runnable`-like objects
          that will be invoked with the entire output dict of this `Runnable`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'kwargs': 'typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any], collections.abc.Mapping[str, typing.Union[langchain_core.runnables.base.Runnable[dict[str, typing.Any], typing.Any], collections.abc.Callable[[dict[str, typing.Any]], typing.Any]]]]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `astream(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, stream_mode: 'StreamMode | Sequence[StreamMode] | None' = None, print_mode: 'StreamMode | Sequence[StreamMode]' = (), output_keys: 'str | Sequence[str] | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None, durability: 'Durability | None' = None, subgraphs: 'bool' = False, debug: 'bool | None' = None, **kwargs: 'Unpack[DeprecatedKwargs]') -> 'AsyncIterator[dict[str, Any] | Any]'`
  Asynchronously stream graph steps for a single input.
  
  Args:
      input: The input to the graph.
      config: The configuration to use for the run.
      context: The static context to use for the run.
          !!! version-added "Added in version 0.6.0"
      stream_mode: The mode to stream output, defaults to `self.stream_mode`.
  
          Options are:
  
          - `"values"`: Emit all values in the state after each step, including interrupts.
              When used with functional API, values are emitted once at the end of the workflow.
          - `"updates"`: Emit only the node or task names and updates returned by the nodes or tasks after each step.
              If multiple updates are made in the same step (e.g. multiple nodes are run) then those updates are emitted separately.
          - `"custom"`: Emit custom data from inside nodes or tasks using `StreamWriter`.
          - `"messages"`: Emit LLM messages token-by-token together with metadata for any LLM invocations inside nodes or tasks.
              - Will be emitted as 2-tuples `(LLM token, metadata)`.
          - `"checkpoints"`: Emit an event when a checkpoint is created, in the same format as returned by `get_state()`.
          - `"tasks"`: Emit events when tasks start and finish, including their results and errors.
          - `"debug"`: Emit debug events with as much information as possible for each step.
  
          You can pass a list as the `stream_mode` parameter to stream multiple modes at once.
          The streamed outputs will be tuples of `(mode, data)`.
  
          See [LangGraph streaming guide](https://docs.langchain.com/oss/python/langgraph/streaming) for more details.
      print_mode: Accepts the same values as `stream_mode`, but only prints the output to the console, for debugging purposes.
  
          Does not affect the output of the graph in any way.
      output_keys: The keys to stream, defaults to all non-context channels.
      interrupt_before: Nodes to interrupt before, defaults to all nodes in the graph.
      interrupt_after: Nodes to interrupt after, defaults to all nodes in the graph.
      durability: The durability mode for the graph execution, defaults to `"async"`.
  
          Options are:
  
          - `"sync"`: Changes are persisted synchronously before the next step starts.
          - `"async"`: Changes are persisted asynchronously while the next step executes.
          - `"exit"`: Changes are persisted only when the graph exits.
      subgraphs: Whether to stream events from inside subgraphs, defaults to `False`.
  
          If `True`, the events will be emitted as tuples `(namespace, data)`,
          or `(namespace, mode, data)` if `stream_mode` is a list,
          where `namespace` is a tuple with the path to the node where a subgraph is invoked,
          e.g. `("parent_node:<task_id>", "child_node:<task_id>")`.
  
          See [LangGraph streaming guide](https://docs.langchain.com/oss/python/langgraph/streaming) for more details.
  
  Yields:
      The output of each step in the graph. The output shape depends on the `stream_mode`.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'stream_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']], NoneType]", 'print_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']]]", 'output_keys': 'str | collections.abc.Sequence[str] | None', 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'durability': "typing.Optional[typing.Literal['sync', 'async', 'exit']]", 'subgraphs': "<class 'bool'>", 'debug': 'bool | None', 'kwargs': 'typing.Unpack[langgraph._internal._typing.DeprecatedKwargs]', 'return': 'collections.abc.AsyncIterator[dict[str, typing.Any] | typing.Any]'}
##### `astream_events(self, input: 'Any', config: 'RunnableConfig | None' = None, *, version: "Literal['v1', 'v2']" = 'v2', include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[StreamEvent]'`
  Generate a stream of events.
  
  Use to create an iterator over `StreamEvent` that provide real-time information
  about the progress of the `Runnable`, including `StreamEvent` from intermediate
  results.
  
  A `StreamEvent` is a dictionary with the following schema:
  
  - `event`: Event names are of the format:
      `on_[runnable_type]_(start|stream|end)`.
  - `name`: The name of the `Runnable` that generated the event.
  - `run_id`: Randomly generated ID associated with the given execution of the
      `Runnable` that emitted the event. A child `Runnable` that gets invoked as
      part of the execution of a parent `Runnable` is assigned its own unique ID.
  - `parent_ids`: The IDs of the parent runnables that generated the event. The
      root `Runnable` will have an empty list. The order of the parent IDs is from
      the root to the immediate parent. Only available for v2 version of the API.
      The v1 version of the API will return an empty list.
  - `tags`: The tags of the `Runnable` that generated the event.
  - `metadata`: The metadata of the `Runnable` that generated the event.
  - `data`: The data associated with the event. The contents of this field
      depend on the type of event. See the table below for more details.
  
  Below is a table that illustrates some events that might be emitted by various
  chains. Metadata fields have been omitted from the table for brevity.
  Chain definitions have been included after the table.
  
  !!! note
      This reference table is for the v2 version of the schema.
  
  | event                  | name                 | chunk                               | input                                             | output                                              |
  | ---------------------- | -------------------- | ----------------------------------- | ------------------------------------------------- | --------------------------------------------------- |
  | `on_chat_model_start`  | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   |                                                     |
  | `on_chat_model_stream` | `'[model name]'`     | `AIMessageChunk(content="hello")`   |                                                   |                                                     |
  | `on_chat_model_end`    | `'[model name]'`     |                                     | `{"messages": [[SystemMessage, HumanMessage]]}`   | `AIMessageChunk(content="hello world")`             |
  | `on_llm_start`         | `'[model name]'`     |                                     | `{'input': 'hello'}`                              |                                                     |
  | `on_llm_stream`        | `'[model name]'`     | `'Hello' `                          |                                                   |                                                     |
  | `on_llm_end`           | `'[model name]'`     |                                     | `'Hello human!'`                                  |                                                     |
  | `on_chain_start`       | `'format_docs'`      |                                     |                                                   |                                                     |
  | `on_chain_stream`      | `'format_docs'`      | `'hello world!, goodbye world!'`    |                                                   |                                                     |
  | `on_chain_end`         | `'format_docs'`      |                                     | `[Document(...)]`                                 | `'hello world!, goodbye world!'`                    |
  | `on_tool_start`        | `'some_tool'`        |                                     | `{"x": 1, "y": "2"}`                              |                                                     |
  | `on_tool_end`          | `'some_tool'`        |                                     |                                                   | `{"x": 1, "y": "2"}`                                |
  | `on_retriever_start`   | `'[retriever name]'` |                                     | `{"query": "hello"}`                              |                                                     |
  | `on_retriever_end`     | `'[retriever name]'` |                                     | `{"query": "hello"}`                              | `[Document(...), ..]`                               |
  | `on_prompt_start`      | `'[template_name]'`  |                                     | `{"question": "hello"}`                           |                                                     |
  | `on_prompt_end`        | `'[template_name]'`  |                                     | `{"question": "hello"}`                           | `ChatPromptValue(messages: [SystemMessage, ...])`   |
  
  In addition to the standard events, users can also dispatch custom events (see example below).
  
  Custom events will be only be surfaced with in the v2 version of the API!
  
  A custom event has following format:
  
  | Attribute   | Type   | Description                                                                                               |
  | ----------- | ------ | --------------------------------------------------------------------------------------------------------- |
  | `name`      | `str`  | A user defined name for the event.                                                                        |
  | `data`      | `Any`  | The data associated with the event. This can be anything, though we suggest making it JSON serializable.  |
  
  Here are declarations associated with the standard events shown above:
  
  `format_docs`:
  
  ```python
  def format_docs(docs: list[Document]) -> str:
      '''Format the docs.'''
      return ", ".join([doc.page_content for doc in docs])
  
  
  format_docs = RunnableLambda(format_docs)
  ```
  
  `some_tool`:
  
  ```python
  @tool
  def some_tool(x: int, y: str) -> dict:
      '''Some_tool.'''
      return {"x": x, "y": y}
  ```
  
  `prompt`:
  
  ```python
  template = ChatPromptTemplate.from_messages(
      [
          ("system", "You are Cat Agent 007"),
          ("human", "{question}"),
      ]
  ).with_config({"run_name": "my_template", "tags": ["my_template"]})
  ```
  
  !!! example
  
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      async def reverse(s: str) -> str:
          return s[::-1]
  
  
      chain = RunnableLambda(func=reverse)
  
      events = [
          event async for event in chain.astream_events("hello", version="v2")
      ]
  
      # Will produce the following events
      # (run_id, and parent_ids has been omitted for brevity):
      [
          {
              "data": {"input": "hello"},
              "event": "on_chain_start",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"chunk": "olleh"},
              "event": "on_chain_stream",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
          {
              "data": {"output": "olleh"},
              "event": "on_chain_end",
              "metadata": {},
              "name": "reverse",
              "tags": [],
          },
      ]
      ```
  
  ```python title="Dispatch custom event"
  from langchain_core.callbacks.manager import (
      adispatch_custom_event,
  )
  from langchain_core.runnables import RunnableLambda, RunnableConfig
  import asyncio
  
  
  async def slow_thing(some_input: str, config: RunnableConfig) -> str:
      """Do something that takes a long time."""
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 1 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      await adispatch_custom_event(
          "progress_event",
          {"message": "Finished step 2 of 3"},
          config=config # Must be included for python < 3.10
      )
      await asyncio.sleep(1) # Placeholder for some slow operation
      return "Done"
  
  slow_thing = RunnableLambda(slow_thing)
  
  async for event in slow_thing.astream_events("some_input", version="v2"):
      print(event)
  ```
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      version: The version of the schema to use, either `'v2'` or `'v1'`.
  
          Users should use `'v2'`.
  
          `'v1'` is for backwards compatibility and will be deprecated
          in `0.4.0`.
  
          No default will be assigned until the API is stabilized.
          custom events will only be surfaced in `'v2'`.
      include_names: Only include events from `Runnable` objects with matching names.
      include_types: Only include events from `Runnable` objects with matching types.
      include_tags: Only include events from `Runnable` objects with matching tags.
      exclude_names: Exclude events from `Runnable` objects with matching names.
      exclude_types: Exclude events from `Runnable` objects with matching types.
      exclude_tags: Exclude events from `Runnable` objects with matching tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
          These will be passed to `astream_log` as this implementation
          of `astream_events` is built on top of `astream_log`.
  
  Yields:
      An async stream of `StreamEvent`.
  
  Raises:
      NotImplementedError: If the version is not `'v1'` or `'v2'`.
##### `astream_log(self, input: 'Any', config: 'RunnableConfig | None' = None, *, diff: 'bool' = True, with_streamed_output_list: 'bool' = True, include_names: 'Sequence[str] | None' = None, include_types: 'Sequence[str] | None' = None, include_tags: 'Sequence[str] | None' = None, exclude_names: 'Sequence[str] | None' = None, exclude_types: 'Sequence[str] | None' = None, exclude_tags: 'Sequence[str] | None' = None, **kwargs: 'Any') -> 'AsyncIterator[RunLogPatch] | AsyncIterator[RunLog]'`
  Stream all output from a `Runnable`, as reported to the callback system.
  
  This includes all inner runs of LLMs, Retrievers, Tools, etc.
  
  Output is streamed as Log objects, which include a list of
  Jsonpatch ops that describe how the state of the run has changed in each
  step, and the final state of the run.
  
  The Jsonpatch ops can be applied in order to construct state.
  
  Args:
      input: The input to the `Runnable`.
      config: The config to use for the `Runnable`.
      diff: Whether to yield diffs between each step or the current state.
      with_streamed_output_list: Whether to yield the `streamed_output` list.
      include_names: Only include logs with these names.
      include_types: Only include logs with these types.
      include_tags: Only include logs with these tags.
      exclude_names: Exclude logs with these names.
      exclude_types: Exclude logs with these types.
      exclude_tags: Exclude logs with these tags.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      A `RunLogPatch` or `RunLog` object.
##### `atransform(self, input: 'AsyncIterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'AsyncIterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of atransform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An async iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.AsyncIterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.AsyncIterator[+Output]'}
##### `aupdate_state(self, config: 'RunnableConfig', values: 'dict[str, Any] | Any', as_node: 'str | None' = None, task_id: 'str | None' = None) -> 'RunnableConfig'`
  Asynchronously update the state of the graph with the given values, as if they came from
  node `as_node`. If `as_node` is not provided, it will be set to the last node
  that updated the state, if not ambiguous.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'values': 'dict[str, typing.Any] | typing.Any', 'as_node': 'str | None', 'task_id': 'str | None', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `batch(self, inputs: 'list[Input]', config: 'RunnableConfig | list[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'list[Output]'`
  Default implementation runs invoke in parallel using a thread pool executor.
  
  The default implementation of batch works well for IO bound runnables.
  
  Subclasses must override this method if they can batch more efficiently;
  e.g., if the underlying `Runnable` uses an API which supports a batch mode.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`. The config supports
          standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work
          to do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Returns:
      A list of outputs from the `Runnable`.
*类型提示*: {'inputs': 'list[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | list[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'list[+Output]'}
##### `batch_as_completed(self, inputs: 'Sequence[Input]', config: 'RunnableConfig | Sequence[RunnableConfig] | None' = None, *, return_exceptions: 'bool' = False, **kwargs: 'Any | None') -> 'Iterator[tuple[int, Output | Exception]]'`
  Run `invoke` in parallel on a list of inputs.
  
  Yields results as they complete.
  
  Args:
      inputs: A list of inputs to the `Runnable`.
      config: A config to use when invoking the `Runnable`.
  
          The config supports standard keys like `'tags'`, `'metadata'` for
          tracing purposes, `'max_concurrency'` for controlling how much work to
          do in parallel, and other keys.
  
          Please refer to `RunnableConfig` for more details.
      return_exceptions: Whether to return exceptions instead of raising them.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      Tuples of the index of the input and the output from the `Runnable`.
*类型提示*: {'inputs': 'collections.abc.Sequence[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | collections.abc.Sequence[langchain_core.runnables.config.RunnableConfig] | None', 'return_exceptions': "<class 'bool'>", 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[tuple[int, typing.Union[+Output, Exception]]]'}
##### `bind(self, **kwargs: 'Any') -> 'Runnable[Input, Output]'`
  Bind arguments to a `Runnable`, returning a new `Runnable`.
  
  Useful when a `Runnable` in a chain requires an argument that is not
  in the output of the previous `Runnable` or included in the user input.
  
  Args:
      **kwargs: The arguments to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the arguments bound.
  
  Example:
      ```python
      from langchain_ollama import ChatOllama
      from langchain_core.output_parsers import StrOutputParser
  
      model = ChatOllama(model="llama3.1")
  
      # Without bind
      chain = model | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two three four five.'
  
      # With bind
      chain = model.bind(stop=["three"]) | StrOutputParser()
  
      chain.invoke("Repeat quoted words exactly: 'One two three four five.'")
      # Output is 'One two'
      ```
*类型提示*: {'kwargs': 'typing.Any', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}
##### `bulk_update_state(self, config: 'RunnableConfig', supersteps: 'Sequence[Sequence[StateUpdate]]') -> 'RunnableConfig'`
  Apply updates to the graph state in bulk. Requires a checkpointer to be set.
  
  Args:
      config: The config to apply the updates to.
      supersteps: A list of supersteps, each including a list of updates to apply sequentially to a graph state.
  
          Each update is a tuple of the form `(values, as_node, task_id)` where `task_id` is optional.
  
  Raises:
      ValueError: If no checkpointer is set or no updates are provided.
      InvalidUpdateError: If an invalid update is provided.
  
  Returns:
      RunnableConfig: The updated config.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'supersteps': 'collections.abc.Sequence[collections.abc.Sequence[langgraph.types.StateUpdate]]', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `clear_cache(self, nodes: 'Sequence[str] | None' = None) -> 'None'`
Clear the cache for the given nodes.
*类型提示*: {'nodes': 'collections.abc.Sequence[str] | None', 'return': "<class 'NoneType'>"}
##### `config_schema(self, *, include: 'Sequence[str] | None' = None) -> 'type[BaseModel]'`
  The type of config this `Runnable` accepts specified as a Pydantic model.
  
  To mark a field as configurable, see the `configurable_fields`
  and `configurable_alternatives` methods.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A Pydantic model that can be used to validate config.
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `copy(self, update: 'dict[str, Any] | None' = None) -> 'Self'`
*类型提示*: {'update': 'dict[str, typing.Any] | None', 'return': 'typing.Self'}
##### `get_config_jsonschema(self, *, include: 'Sequence[str] | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the config of the `Runnable`.
  
  Args:
      include: A list of fields to include in the config schema.
  
  Returns:
      A JSON schema that represents the config of the `Runnable`.
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'include': 'collections.abc.Sequence[str] | None', 'return': 'dict[str, typing.Any]'}
##### `get_context_jsonschema(self) -> 'dict[str, Any] | None'`
*类型提示*: {'return': 'dict[str, typing.Any] | None'}
##### `get_graph(self, config: 'RunnableConfig | None' = None, *, xray: 'int | bool' = False) -> 'Graph'`
Return a drawable representation of the computation graph.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'xray': 'int | bool', 'return': "<class 'langchain_core.runnables.graph.Graph'>"}
##### `get_input_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the input to the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the input to the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_input_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_input_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate input to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic input schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an input schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate input.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_name(self, suffix: 'str | None' = None, *, name: 'str | None' = None) -> 'str'`
  Get the name of the `Runnable`.
  
  Args:
      suffix: An optional suffix to append to the name.
      name: An optional name to use instead of the `Runnable`'s name.
  
  Returns:
      The name of the `Runnable`.
*类型提示*: {'suffix': 'str | None', 'name': 'str | None', 'return': "<class 'str'>"}
##### `get_output_jsonschema(self, config: 'RunnableConfig | None' = None) -> 'dict[str, Any]'`
  Get a JSON schema that represents the output of the `Runnable`.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A JSON schema that represents the output of the `Runnable`.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(add_one)
  
      print(runnable.get_output_jsonschema())
      ```
  
  !!! version-added "Added in `langchain-core` 0.3.0"
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'dict[str, typing.Any]'}
##### `get_output_schema(self, config: 'RunnableConfig | None' = None) -> 'type[BaseModel]'`
  Get a Pydantic model that can be used to validate output to the `Runnable`.
  
  `Runnable` objects that leverage the `configurable_fields` and
  `configurable_alternatives` methods will have a dynamic output schema that
  depends on which configuration the `Runnable` is invoked with.
  
  This method allows to get an output schema for a specific configuration.
  
  Args:
      config: A config to use when generating the schema.
  
  Returns:
      A Pydantic model that can be used to validate output.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'return': 'type[pydantic.main.BaseModel]'}
##### `get_prompts(self, config: 'RunnableConfig | None' = None) -> 'list[BasePromptTemplate]'`
Return a list of prompts used by this `Runnable`.
##### `get_state(self, config: 'RunnableConfig', *, subgraphs: 'bool' = False) -> 'StateSnapshot'`
Get the current state of the graph.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'subgraphs': "<class 'bool'>", 'return': "<class 'langgraph.types.StateSnapshot'>"}
##### `get_state_history(self, config: 'RunnableConfig', *, filter: 'dict[str, Any] | None' = None, before: 'RunnableConfig | None' = None, limit: 'int | None' = None) -> 'Iterator[StateSnapshot]'`
Get the history of the state of the graph.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'filter': 'dict[str, typing.Any] | None', 'before': 'langchain_core.runnables.config.RunnableConfig | None', 'limit': 'int | None', 'return': 'collections.abc.Iterator[langgraph.types.StateSnapshot]'}
##### `get_subgraphs(self, *, namespace: 'str | None' = None, recurse: 'bool' = False) -> 'Iterator[tuple[str, PregelProtocol]]'`
  Get the subgraphs of the graph.
  
  Args:
      namespace: The namespace to filter the subgraphs by.
      recurse: Whether to recurse into the subgraphs.
          If `False`, only the immediate subgraphs will be returned.
  
  Returns:
      An iterator of the `(namespace, subgraph)` pairs.
*类型提示*: {'namespace': 'str | None', 'recurse': "<class 'bool'>", 'return': 'collections.abc.Iterator[tuple[str, langgraph.pregel.protocol.PregelProtocol]]'}
##### `invoke(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, stream_mode: 'StreamMode' = 'values', print_mode: 'StreamMode | Sequence[StreamMode]' = (), output_keys: 'str | Sequence[str] | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None, durability: 'Durability | None' = None, **kwargs: 'Any') -> 'dict[str, Any] | Any'`
  Run the graph with a single input and config.
  
  Args:
      input: The input data for the graph. It can be a dictionary or any other type.
      config: The configuration for the graph run.
      context: The static context to use for the run.
          !!! version-added "Added in version 0.6.0"
      stream_mode: The stream mode for the graph run.
      print_mode: Accepts the same values as `stream_mode`, but only prints the output to the console, for debugging purposes.
  
          Does not affect the output of the graph in any way.
      output_keys: The output keys to retrieve from the graph run.
      interrupt_before: The nodes to interrupt the graph run before.
      interrupt_after: The nodes to interrupt the graph run after.
      durability: The durability mode for the graph execution, defaults to `"async"`.
  
          Options are:
  
          - `"sync"`: Changes are persisted synchronously before the next step starts.
          - `"async"`: Changes are persisted asynchronously while the next step executes.
          - `"exit"`: Changes are persisted only when the graph exits.
      **kwargs: Additional keyword arguments to pass to the graph run.
  
  Returns:
      The output of the graph run. If `stream_mode` is `"values"`, it returns the latest output.
      If `stream_mode` is not `"values"`, it returns a list of output chunks.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'stream_mode': "typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']", 'print_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']]]", 'output_keys': 'str | collections.abc.Sequence[str] | None', 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'durability': "typing.Optional[typing.Literal['sync', 'async', 'exit']]", 'kwargs': 'typing.Any', 'return': 'dict[str, typing.Any] | typing.Any'}
##### `map(self) -> 'Runnable[list[Input], list[Output]]'`
  Return a new `Runnable` that maps a list of inputs to a list of outputs.
  
  Calls `invoke` with each input.
  
  Returns:
      A new `Runnable` that maps a list of inputs to a list of outputs.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def _lambda(x: int) -> int:
          return x + 1
  
  
      runnable = RunnableLambda(_lambda)
      print(runnable.map().invoke([1, 2, 3]))  # [2, 3, 4]
      ```
*类型提示*: {'return': 'langchain_core.runnables.base.Runnable[list[-Input], list[+Output]]'}
##### `pick(self, keys: 'str | list[str]') -> 'RunnableSerializable[Any, Any]'`
  Pick keys from the output `dict` of this `Runnable`.
  
  !!! example "Pick a single key"
  
      ```python
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
      chain = RunnableMap(str=as_str, json=as_json)
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3]}
  
      json_only_chain = chain.pick("json")
      json_only_chain.invoke("[1, 2, 3]")
      # -> [1, 2, 3]
      ```
  
  !!! example "Pick a list of keys"
  
      ```python
      from typing import Any
  
      import json
  
      from langchain_core.runnables import RunnableLambda, RunnableMap
  
      as_str = RunnableLambda(str)
      as_json = RunnableLambda(json.loads)
  
  
      def as_bytes(x: Any) -> bytes:
          return bytes(x, "utf-8")
  
  
      chain = RunnableMap(
          str=as_str, json=as_json, bytes=RunnableLambda(as_bytes)
      )
  
      chain.invoke("[1, 2, 3]")
      # -> {"str": "[1, 2, 3]", "json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
  
      json_and_bytes_chain = chain.pick(["json", "bytes"])
      json_and_bytes_chain.invoke("[1, 2, 3]")
      # -> {"json": [1, 2, 3], "bytes": b"[1, 2, 3]"}
      ```
  
  Args:
      keys: A key or list of keys to pick from the output dict.
  
  Returns:
      a new `Runnable`.
*类型提示*: {'keys': 'str | list[str]', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[Any, Any]'>"}
##### `pipe(self, *others: 'Runnable[Any, Other] | Callable[[Any], Other]', name: 'str | None' = None) -> 'RunnableSerializable[Input, Other]'`
  Pipe `Runnable` objects.
  
  Compose this `Runnable` with `Runnable`-like objects to make a
  `RunnableSequence`.
  
  Equivalent to `RunnableSequence(self, *others)` or `self | others[0] | ...`
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
  
      def add_one(x: int) -> int:
          return x + 1
  
  
      def mul_two(x: int) -> int:
          return x * 2
  
  
      runnable_1 = RunnableLambda(add_one)
      runnable_2 = RunnableLambda(mul_two)
      sequence = runnable_1.pipe(runnable_2)
      # Or equivalently:
      # sequence = runnable_1 | runnable_2
      # sequence = RunnableSequence(first=runnable_1, last=runnable_2)
      sequence.invoke(1)
      await sequence.ainvoke(1)
      # -> 4
  
      sequence.batch([1, 2, 3])
      await sequence.abatch([1, 2, 3])
      # -> [4, 6, 8]
      ```
  
  Args:
      *others: Other `Runnable` or `Runnable`-like objects to compose
      name: An optional name for the resulting `RunnableSequence`.
  
  Returns:
      A new `Runnable`.
*类型提示*: {'others': 'typing.Union[langchain_core.runnables.base.Runnable[typing.Any, ~Other], collections.abc.Callable[[typing.Any], ~Other]]', 'name': 'str | None', 'return': "<class 'langchain_core.runnables.base.RunnableSerializable[TypeVar, TypeVar]'>"}
##### `stream(self, input: 'InputT | Command | None', config: 'RunnableConfig | None' = None, *, context: 'ContextT | None' = None, stream_mode: 'StreamMode | Sequence[StreamMode] | None' = None, print_mode: 'StreamMode | Sequence[StreamMode]' = (), output_keys: 'str | Sequence[str] | None' = None, interrupt_before: 'All | Sequence[str] | None' = None, interrupt_after: 'All | Sequence[str] | None' = None, durability: 'Durability | None' = None, subgraphs: 'bool' = False, debug: 'bool | None' = None, **kwargs: 'Unpack[DeprecatedKwargs]') -> 'Iterator[dict[str, Any] | Any]'`
  Stream graph steps for a single input.
  
  Args:
      input: The input to the graph.
      config: The configuration to use for the run.
      context: The static context to use for the run.
          !!! version-added "Added in version 0.6.0"
      stream_mode: The mode to stream output, defaults to `self.stream_mode`.
  
          Options are:
  
          - `"values"`: Emit all values in the state after each step, including interrupts.
              When used with functional API, values are emitted once at the end of the workflow.
          - `"updates"`: Emit only the node or task names and updates returned by the nodes or tasks after each step.
              If multiple updates are made in the same step (e.g. multiple nodes are run) then those updates are emitted separately.
          - `"custom"`: Emit custom data from inside nodes or tasks using `StreamWriter`.
          - `"messages"`: Emit LLM messages token-by-token together with metadata for any LLM invocations inside nodes or tasks.
              - Will be emitted as 2-tuples `(LLM token, metadata)`.
          - `"checkpoints"`: Emit an event when a checkpoint is created, in the same format as returned by `get_state()`.
          - `"tasks"`: Emit events when tasks start and finish, including their results and errors.
          - `"debug"`: Emit debug events with as much information as possible for each step.
  
          You can pass a list as the `stream_mode` parameter to stream multiple modes at once.
          The streamed outputs will be tuples of `(mode, data)`.
  
          See [LangGraph streaming guide](https://docs.langchain.com/oss/python/langgraph/streaming) for more details.
      print_mode: Accepts the same values as `stream_mode`, but only prints the output to the console, for debugging purposes.
  
          Does not affect the output of the graph in any way.
      output_keys: The keys to stream, defaults to all non-context channels.
      interrupt_before: Nodes to interrupt before, defaults to all nodes in the graph.
      interrupt_after: Nodes to interrupt after, defaults to all nodes in the graph.
      durability: The durability mode for the graph execution, defaults to `"async"`.
  
          Options are:
  
          - `"sync"`: Changes are persisted synchronously before the next step starts.
          - `"async"`: Changes are persisted asynchronously while the next step executes.
          - `"exit"`: Changes are persisted only when the graph exits.
      subgraphs: Whether to stream events from inside subgraphs, defaults to `False`.
  
          If `True`, the events will be emitted as tuples `(namespace, data)`,
          or `(namespace, mode, data)` if `stream_mode` is a list,
          where `namespace` is a tuple with the path to the node where a subgraph is invoked,
          e.g. `("parent_node:<task_id>", "child_node:<task_id>")`.
  
          See [LangGraph streaming guide](https://docs.langchain.com/oss/python/langgraph/streaming) for more details.
  
  Yields:
      The output of each step in the graph. The output shape depends on the `stream_mode`.
*类型提示*: {'input': 'typing.Union[~InputT, langgraph.types.Command, NoneType]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'context': 'typing.Optional[~ContextT]', 'stream_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']], NoneType]", 'print_mode': "typing.Union[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom'], collections.abc.Sequence[typing.Literal['values', 'updates', 'checkpoints', 'tasks', 'debug', 'messages', 'custom']]]", 'output_keys': 'str | collections.abc.Sequence[str] | None', 'interrupt_before': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'interrupt_after': "typing.Union[typing.Literal['*'], collections.abc.Sequence[str], NoneType]", 'durability': "typing.Optional[typing.Literal['sync', 'async', 'exit']]", 'subgraphs': "<class 'bool'>", 'debug': 'bool | None', 'kwargs': 'typing.Unpack[langgraph._internal._typing.DeprecatedKwargs]', 'return': 'collections.abc.Iterator[dict[str, typing.Any] | typing.Any]'}
##### `transform(self, input: 'Iterator[Input]', config: 'RunnableConfig | None' = None, **kwargs: 'Any | None') -> 'Iterator[Output]'`
  Transform inputs to outputs.
  
  Default implementation of transform, which buffers input and calls `astream`.
  
  Subclasses must override this method if they can start producing output while
  input is still being generated.
  
  Args:
      input: An iterator of inputs to the `Runnable`.
      config: The config to use for the `Runnable`.
      **kwargs: Additional keyword arguments to pass to the `Runnable`.
  
  Yields:
      The output of the `Runnable`.
*类型提示*: {'input': 'collections.abc.Iterator[-Input]', 'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any | None', 'return': 'collections.abc.Iterator[+Output]'}
##### `update_state(self, config: 'RunnableConfig', values: 'dict[str, Any] | Any | None', as_node: 'str | None' = None, task_id: 'str | None' = None) -> 'RunnableConfig'`
  Update the state of the graph with the given values, as if they came from
  node `as_node`. If `as_node` is not provided, it will be set to the last node
  that updated the state, if not ambiguous.
*类型提示*: {'config': "<class 'langchain_core.runnables.config.RunnableConfig'>", 'values': 'dict[str, typing.Any] | typing.Any | None', 'as_node': 'str | None', 'task_id': 'str | None', 'return': "<class 'langchain_core.runnables.config.RunnableConfig'>"}
##### `validate(self) -> 'Self'`
*类型提示*: {'return': 'typing.Self'}
##### `with_alisteners(self, *, on_start: 'AsyncListener | None' = None, on_end: 'AsyncListener | None' = None, on_error: 'AsyncListener | None' = None) -> 'Runnable[Input, Output]'`
  Bind async lifecycle listeners to a `Runnable`.
  
  Returns a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called asynchronously before the `Runnable` starts running,
          with the `Run` object.
      on_end: Called asynchronously after the `Runnable` finishes running,
          with the `Run` object.
      on_error: Called asynchronously if the `Runnable` throws an error,
          with the `Run` object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda, Runnable
      from datetime import datetime, timezone
      import time
      import asyncio
  
  
      def format_t(timestamp: float) -> str:
          return datetime.fromtimestamp(timestamp, tz=timezone.utc).isoformat()
  
  
      async def test_runnable(time_to_sleep: int):
          print(f"Runnable[{time_to_sleep}s]: starts at {format_t(time.time())}")
          await asyncio.sleep(time_to_sleep)
          print(f"Runnable[{time_to_sleep}s]: ends at {format_t(time.time())}")
  
  
      async def fn_start(run_obj: Runnable):
          print(f"on start callback starts at {format_t(time.time())}")
          await asyncio.sleep(3)
          print(f"on start callback ends at {format_t(time.time())}")
  
  
      async def fn_end(run_obj: Runnable):
          print(f"on end callback starts at {format_t(time.time())}")
          await asyncio.sleep(2)
          print(f"on end callback ends at {format_t(time.time())}")
  
  
      runnable = RunnableLambda(test_runnable).with_alisteners(
          on_start=fn_start, on_end=fn_end
      )
  
  
      async def concurrent_runs():
          await asyncio.gather(runnable.ainvoke(2), runnable.ainvoke(3))
  
  
      asyncio.run(concurrent_runs())
      # Result:
      # on start callback starts at 2025-03-01T07:05:22.875378+00:00
      # on start callback starts at 2025-03-01T07:05:22.875495+00:00
      # on start callback ends at 2025-03-01T07:05:25.878862+00:00
      # on start callback ends at 2025-03-01T07:05:25.878947+00:00
      # Runnable[2s]: starts at 2025-03-01T07:05:25.879392+00:00
      # Runnable[3s]: starts at 2025-03-01T07:05:25.879804+00:00
      # Runnable[2s]: ends at 2025-03-01T07:05:27.881998+00:00
      # on end callback starts at 2025-03-01T07:05:27.882360+00:00
      # Runnable[3s]: ends at 2025-03-01T07:05:28.881737+00:00
      # on end callback starts at 2025-03-01T07:05:28.882428+00:00
      # on end callback ends at 2025-03-01T07:05:29.883893+00:00
      # on end callback ends at 2025-03-01T07:05:30.884831+00:00
      ```
##### `with_config(self, config: 'RunnableConfig | None' = None, **kwargs: 'Any') -> 'Self'`
Create a copy of the Pregel object with an updated config.
*类型提示*: {'config': 'langchain_core.runnables.config.RunnableConfig | None', 'kwargs': 'typing.Any', 'return': 'typing.Self'}
##### `with_fallbacks(self, fallbacks: 'Sequence[Runnable[Input, Output]]', *, exceptions_to_handle: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), exception_key: 'str | None' = None) -> 'RunnableWithFallbacksT[Input, Output]'`
  Add fallbacks to a `Runnable`, returning a new `Runnable`.
  
  The new `Runnable` will try the original `Runnable`, and then each fallback
  in order, upon failures.
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
  
  Example:
      ```python
      from typing import Iterator
  
      from langchain_core.runnables import RunnableGenerator
  
  
      def _generate_immediate_error(input: Iterator) -> Iterator[str]:
          raise ValueError()
          yield ""
  
  
      def _generate(input: Iterator) -> Iterator[str]:
          yield from "foo bar"
  
  
      runnable = RunnableGenerator(_generate_immediate_error).with_fallbacks(
          [RunnableGenerator(_generate)]
      )
      print("".join(runnable.stream({})))  # foo bar
      ```
  
  Args:
      fallbacks: A sequence of runnables to try if the original `Runnable`
          fails.
      exceptions_to_handle: A tuple of exception types to handle.
      exception_key: If `string` is specified then handled exceptions will be
          passed to fallbacks as part of the input under the specified key.
  
          If `None`, exceptions will not be passed to fallbacks.
  
          If used, the base `Runnable` and its fallbacks must accept a
          dictionary as input.
  
  Returns:
      A new `Runnable` that will try the original `Runnable`, and then each
          Fallback in order, upon failures.
##### `with_listeners(self, *, on_start: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_end: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None, on_error: 'Callable[[Run], None] | Callable[[Run, RunnableConfig], None] | None' = None) -> 'Runnable[Input, Output]'`
  Bind lifecycle listeners to a `Runnable`, returning a new `Runnable`.
  
  The Run object contains information about the run, including its `id`,
  `type`, `input`, `output`, `error`, `start_time`, `end_time`, and
  any tags or metadata added to the run.
  
  Args:
      on_start: Called before the `Runnable` starts running, with the `Run`
          object.
      on_end: Called after the `Runnable` finishes running, with the `Run`
          object.
      on_error: Called if the `Runnable` throws an error, with the `Run`
          object.
  
  Returns:
      A new `Runnable` with the listeners bound.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
      from langchain_core.tracers.schemas import Run
  
      import time
  
  
      def test_runnable(time_to_sleep: int):
          time.sleep(time_to_sleep)
  
  
      def fn_start(run_obj: Run):
          print("start_time:", run_obj.start_time)
  
  
      def fn_end(run_obj: Run):
          print("end_time:", run_obj.end_time)
  
  
      chain = RunnableLambda(test_runnable).with_listeners(
          on_start=fn_start, on_end=fn_end
      )
      chain.invoke(2)
      ```
##### `with_retry(self, *, retry_if_exception_type: 'tuple[type[BaseException], ...]' = (<class 'Exception'>,), wait_exponential_jitter: 'bool' = True, exponential_jitter_params: 'ExponentialJitterParams | None' = None, stop_after_attempt: 'int' = 3) -> 'Runnable[Input, Output]'`
  Create a new `Runnable` that retries the original `Runnable` on exceptions.
  
  Args:
      retry_if_exception_type: A tuple of exception types to retry on.
      wait_exponential_jitter: Whether to add jitter to the wait
          time between retries.
      stop_after_attempt: The maximum number of attempts to make before
          giving up.
      exponential_jitter_params: Parameters for
          `tenacity.wait_exponential_jitter`. Namely: `initial`, `max`,
          `exp_base`, and `jitter` (all `float` values).
  
  Returns:
      A new `Runnable` that retries the original `Runnable` on exceptions.
  
  Example:
      ```python
      from langchain_core.runnables import RunnableLambda
  
      count = 0
  
  
      def _lambda(x: int) -> None:
          global count
          count = count + 1
          if x == 1:
              raise ValueError("x is 1")
          else:
              pass
  
  
      runnable = RunnableLambda(_lambda)
      try:
          runnable.with_retry(
              stop_after_attempt=2,
              retry_if_exception_type=(ValueError,),
          ).invoke(1)
      except ValueError:
          pass
  
      assert count == 2
      ```
##### `with_types(self, *, input_type: 'type[Input] | None' = None, output_type: 'type[Output] | None' = None) -> 'Runnable[Input, Output]'`
  Bind input and output types to a `Runnable`, returning a new `Runnable`.
  
  Args:
      input_type: The input type to bind to the `Runnable`.
      output_type: The output type to bind to the `Runnable`.
  
  Returns:
      A new `Runnable` with the types bound.
*类型提示*: {'input_type': 'type[-Input] | None', 'output_type': 'type[+Output] | None', 'return': 'langchain_core.runnables.base.Runnable[-Input, +Output]'}

#### 模块: `langgraph.runtime`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/runtime.py`


## 类
###### 类: `Runtime`(Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/runtime.py`

**描述**:
  Convenience class that bundles run-scoped context and other runtime utilities.
  
  !!! version-added "Added in version v0.6.0"
  
  Example:
  
  ```python
  from typing import TypedDict
  from langgraph.graph import StateGraph
  from dataclasses import dataclass
  from langgraph.runtime import Runtime
  from langgraph.store.memory import InMemoryStore
  
  
  @dataclass
  class Context:  # (1)!
      user_id: str
  
  
  class State(TypedDict, total=False):
      response: str
  
  
  store = InMemoryStore()  # (2)!
  store.put(("users",), "user_123", {"name": "Alice"})
  
  
  def personalized_greeting(state: State, runtime: Runtime[Context]) -> State:
      '''Generate personalized greeting using runtime context and store.'''
      user_id = runtime.context.user_id  # (3)!
      name = "unknown_user"
      if runtime.store:
          if memory := runtime.store.get(("users",), user_id):
              name = memory.value["name"]
  
      response = f"Hello {name}! Nice to see you again."
      return {"response": response}
  
  
  graph = (
      StateGraph(state_schema=State, context_schema=Context)
      .add_node("personalized_greeting", personalized_greeting)
      .set_entry_point("personalized_greeting")
      .set_finish_point("personalized_greeting")
      .compile(store=store)
  )
  
  result = graph.invoke({}, context=Context(user_id="user_123"))
  print(result)
  # > {'response': 'Hello Alice! Nice to see you again.'}
  ```
  
  1. Define a schema for the runtime context.
  2. Create a store to persist memories and other information.
  3. Use the runtime context to access the `user_id`.

**属性**:
- `context`: member_descriptor
- `previous`: member_descriptor
- `store`: member_descriptor
- `stream_writer`: member_descriptor

**方法**:
##### `merge(self, other: 'Runtime[ContextT]') -> 'Runtime[ContextT]'`
  Merge two runtimes together.
  
  If a value is not provided in the other runtime, the value from the current runtime is used.
*类型提示*: {'other': 'langgraph.runtime.Runtime[~ContextT]', 'return': 'langgraph.runtime.Runtime[~ContextT]'}
##### `override(self, **overrides: 'Unpack[_RuntimeOverrides[ContextT]]') -> 'Runtime[ContextT]'`
Replace the runtime with a new runtime with the given overrides.
*类型提示*: {'overrides': 'typing.Unpack[langgraph.runtime._RuntimeOverrides[~ContextT]]', 'return': 'langgraph.runtime.Runtime[~ContextT]'}


## 函数
###### 函数: `get_runtime`
**签名**: `get_runtime(context_schema: 'type[ContextT] | None' = None) -> 'Runtime[ContextT]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/runtime.py`

**描述**:
  Get the runtime for the current graph run.
  
  Args:
      context_schema: Optional schema used for type hinting the return type of the runtime.
  
  Returns:
      The runtime for the current graph run.

**类型提示**:
- `context_schema`: type[~ContextT] | None
- `return`: langgraph.runtime.Runtime[~ContextT]


## 常量
- `DEFAULT_RUNTIME` (Runtime): Runtime(context=None, store=None, stream_writer=<function _no_op_stream_writer at 0x111b42e80>, prev...
#### 模块: `langgraph.store`


## 子模块
###### 模块: `langgraph.store.base`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/__init__.py`

**描述**:
  Base classes and types for persistent key-value stores.
  
  Stores provide long-term memory that persists across threads and conversations.
  Supports hierarchical namespaces, key-value storage, and optional vector search.
  
  Core types:
      - `BaseStore`: Store interface with sync/async operations
      - `Item`: Stored key-value pairs with metadata
      - `Op`: Get/Put/Search/List operations


## 类
######## 类: `BaseStore`(ABC)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/__init__.py`

**描述**:
  Abstract base class for persistent key-value stores.
  
  Stores enable persistence and memory that can be shared across threads,
  scoped to user IDs, assistant IDs, or other arbitrary namespaces.
  Some implementations may support semantic search capabilities through
  an optional `index` configuration.
  
  Note:
      Semantic search capabilities vary by implementation and are typically
      disabled by default. Stores that support this feature can be configured
      by providing an `index` configuration at creation time. Without this
      configuration, semantic search is disabled and any `index` arguments
      to storage operations will have no effect.
  
      Similarly, TTL (time-to-live) support is disabled by default.
      Subclasses must explicitly set `supports_ttl = True` to enable this feature.

**属性**:
- `supports_ttl`: bool
- `ttl_config`: NoneType

**方法**:
##### `abatch(self, ops: 'Iterable[Op]') -> 'list[Result]'`
  Execute multiple operations asynchronously in a single batch.
  
  Args:
      ops: An iterable of operations to execute.
  
  Returns:
      A list of results, where each result corresponds to an operation in the input.
      The order of results matches the order of input operations.
*类型提示*: {'ops': 'collections.abc.Iterable[langgraph.store.base.GetOp | langgraph.store.base.SearchOp | langgraph.store.base.PutOp | langgraph.store.base.ListNamespacesOp]', 'return': 'list[langgraph.store.base.Item | list[langgraph.store.base.Item] | list[langgraph.store.base.SearchItem] | list[tuple[str, ...]] | None]'}
##### `adelete(self, namespace: 'tuple[str, ...]', key: 'str') -> 'None'`
  Asynchronously delete an item.
  
  Args:
      namespace: Hierarchical path for the item.
      key: Unique identifier within the namespace.
*类型提示*: {'namespace': 'tuple[str, ...]', 'key': "<class 'str'>", 'return': "<class 'NoneType'>"}
##### `aget(self, namespace: 'tuple[str, ...]', key: 'str', *, refresh_ttl: 'bool | None' = None) -> 'Item | None'`
  Asynchronously retrieve a single item.
  
  Args:
      namespace: Hierarchical path for the item.
      key: Unique identifier within the namespace.
  
  Returns:
      The retrieved item or `None` if not found.
*类型提示*: {'namespace': 'tuple[str, ...]', 'key': "<class 'str'>", 'refresh_ttl': 'bool | None', 'return': 'langgraph.store.base.Item | None'}
##### `alist_namespaces(self, *, prefix: 'NamespacePath | None' = None, suffix: 'NamespacePath | None' = None, max_depth: 'int | None' = None, limit: 'int' = 100, offset: 'int' = 0) -> 'list[tuple[str, ...]]'`
  List and filter namespaces in the store asynchronously.
  
  Used to explore the organization of data,
  find specific collections, or navigate the namespace hierarchy.
  
  Args:
      prefix: Filter namespaces that start with this path.
      suffix: Filter namespaces that end with this path.
      max_depth: Return namespaces up to this depth in the hierarchy.
          Namespaces deeper than this level will be truncated to this depth.
      limit: Maximum number of namespaces to return.
      offset: Number of namespaces to skip for pagination.
  
  Returns:
      A list of namespace tuples that match the criteria. Each tuple represents a
          full namespace path up to `max_depth`.
  
  ???+ example "Examples"
  
      Setting `max_depth=3` with existing namespaces:
      ```python
      # Given the following namespaces:
      # ("a", "b", "c")
      # ("a", "b", "d", "e")
      # ("a", "b", "d", "i")
      # ("a", "b", "f")
      # ("a", "c", "f")
  
      await store.alist_namespaces(prefix=("a", "b"), max_depth=3)
      # Returns: [("a", "b", "c"), ("a", "b", "d"), ("a", "b", "f")]
      ```
*类型提示*: {'prefix': "tuple[typing.Union[str, typing.Literal['*']], ...] | None", 'suffix': "tuple[typing.Union[str, typing.Literal['*']], ...] | None", 'max_depth': 'int | None', 'limit': "<class 'int'>", 'offset': "<class 'int'>", 'return': 'list[tuple[str, ...]]'}
##### `aput(self, namespace: 'tuple[str, ...]', key: 'str', value: 'dict[str, Any]', index: 'Literal[False] | list[str] | None' = None, *, ttl: 'float | None | NotProvided' = NOT_GIVEN) -> 'None'`
  Asynchronously store or update an item in the store.
  
  Args:
      namespace: Hierarchical path for the item, represented as a tuple of strings.
          Example: `("documents", "user123")`
      key: Unique identifier within the namespace. Together with namespace forms
          the complete path to the item.
      value: Dictionary containing the item's data. Must contain string keys
          and JSON-serializable values.
      index: Controls how the item's fields are indexed for search:
  
          - None (default): Use `fields` you configured when creating the store (if any)
              If you do not initialize the store with indexing capabilities,
              the `index` parameter will be ignored
          - False: Disable indexing for this item
          - `list[str]`: List of field paths to index, supporting:
              - Nested fields: `"metadata.title"`
              - Array access: `"chapters[*].content"` (each indexed separately)
              - Specific indices: `"authors[0].name"`
      ttl: Time to live in minutes. Support for this argument depends on your store adapter.
          If specified, the item will expire after this many minutes from when it was last accessed.
          None means no expiration. Expired runs will be deleted opportunistically.
          By default, the expiration timer refreshes on both read operations (get/search)
          and write operations (put/update), whenever the item is included in the operation.
  
  Note:
      Indexing support depends on your store implementation.
      If you do not initialize the store with indexing capabilities,
      the `index` parameter will be ignored.
  
      Similarly, TTL support depends on the specific store implementation.
      Some implementations may not support expiration of items.
  
  ???+ example "Examples"
  
      Store item. Indexing depends on how you configure the store:
  
      ```python
      await store.aput(("docs",), "report", {"memory": "Will likes ai"})
      ```
  
      Do not index item for semantic search. Still accessible through `get()`
      and `search()` operations but won't have a vector representation.
  
      ```python
      await store.aput(("docs",), "report", {"memory": "Will likes ai"}, index=False)
      ```
  
      Index specific fields for search (if store configured to index items):
  
      ```python
      await store.aput(
          ("docs",),
          "report",
          {
              "memory": "Will likes ai",
              "context": [{"content": "..."}, {"content": "..."}]
          },
          index=["memory", "context[*].content"]
      )
      ```
*类型提示*: {'namespace': 'tuple[str, ...]', 'key': "<class 'str'>", 'value': 'dict[str, typing.Any]', 'index': 'typing.Union[typing.Literal[False], list[str], NoneType]', 'ttl': 'float | None | langgraph.store.base.NotProvided', 'return': "<class 'NoneType'>"}
##### `asearch(self, namespace_prefix: 'tuple[str, ...]', /, *, query: 'str | None' = None, filter: 'dict[str, Any] | None' = None, limit: 'int' = 10, offset: 'int' = 0, refresh_ttl: 'bool | None' = None) -> 'list[SearchItem]'`
  Asynchronously search for items within a namespace prefix.
  
  Args:
      namespace_prefix: Hierarchical path prefix to search within.
      query: Optional query for natural language search.
      filter: Key-value pairs to filter results.
      limit: Maximum number of items to return.
      offset: Number of items to skip before returning results.
      refresh_ttl: Whether to refresh TTLs for the returned items.
          If `None`, uses the store's `TTLConfig.refresh_default` setting.
          If `TTLConfig` is not provided or no TTL is specified, this argument is ignored.
  
  Returns:
      List of items matching the search criteria.
  
  ???+ example "Examples"
  
      Basic filtering:
  
      ```python
      # Search for documents with specific metadata
      results = await store.asearch(
          ("docs",),
          filter={"type": "article", "status": "published"}
      )
      ```
  
      Natural language search (requires vector store implementation):
  
      ```python
      # Initialize store with embedding configuration
      store = YourStore( # e.g., InMemoryStore, AsyncPostgresStore
          index={
              "dims": 1536,  # embedding dimensions
              "embed": your_embedding_function,  # function to create embeddings
              "fields": ["text"]  # fields to embed
          }
      )
  
      # Search for semantically similar documents
  
      results = await store.asearch(
          ("docs",),
          query="machine learning applications in healthcare",
          filter={"type": "research_paper"},
          limit=5
      )
      ```
  
      !!! note
  
          Natural language search support depends on your store implementation
          and requires proper embedding configuration.
*类型提示*: {'namespace_prefix': 'tuple[str, ...]', 'query': 'str | None', 'filter': 'dict[str, typing.Any] | None', 'limit': "<class 'int'>", 'offset': "<class 'int'>", 'refresh_ttl': 'bool | None', 'return': 'list[langgraph.store.base.SearchItem]'}
##### `batch(self, ops: 'Iterable[Op]') -> 'list[Result]'`
  Execute multiple operations synchronously in a single batch.
  
  Args:
      ops: An iterable of operations to execute.
  
  Returns:
      A list of results, where each result corresponds to an operation in the input.
      The order of results matches the order of input operations.
*类型提示*: {'ops': 'collections.abc.Iterable[langgraph.store.base.GetOp | langgraph.store.base.SearchOp | langgraph.store.base.PutOp | langgraph.store.base.ListNamespacesOp]', 'return': 'list[langgraph.store.base.Item | list[langgraph.store.base.Item] | list[langgraph.store.base.SearchItem] | list[tuple[str, ...]] | None]'}
##### `delete(self, namespace: 'tuple[str, ...]', key: 'str') -> 'None'`
  Delete an item.
  
  Args:
      namespace: Hierarchical path for the item.
      key: Unique identifier within the namespace.
*类型提示*: {'namespace': 'tuple[str, ...]', 'key': "<class 'str'>", 'return': "<class 'NoneType'>"}
##### `get(self, namespace: 'tuple[str, ...]', key: 'str', *, refresh_ttl: 'bool | None' = None) -> 'Item | None'`
  Retrieve a single item.
  
  Args:
      namespace: Hierarchical path for the item.
      key: Unique identifier within the namespace.
      refresh_ttl: Whether to refresh TTLs for the returned item.
          If `None`, uses the store's default `refresh_ttl` setting.
          If no TTL is specified, this argument is ignored.
  
  Returns:
      The retrieved item or `None` if not found.
*类型提示*: {'namespace': 'tuple[str, ...]', 'key': "<class 'str'>", 'refresh_ttl': 'bool | None', 'return': 'langgraph.store.base.Item | None'}
##### `list_namespaces(self, *, prefix: 'NamespacePath | None' = None, suffix: 'NamespacePath | None' = None, max_depth: 'int | None' = None, limit: 'int' = 100, offset: 'int' = 0) -> 'list[tuple[str, ...]]'`
  List and filter namespaces in the store.
  
  Used to explore the organization of data,
  find specific collections, or navigate the namespace hierarchy.
  
  Args:
      prefix: Filter namespaces that start with this path.
      suffix: Filter namespaces that end with this path.
      max_depth: Return namespaces up to this depth in the hierarchy.
          Namespaces deeper than this level will be truncated.
      limit: Maximum number of namespaces to return.
      offset: Number of namespaces to skip for pagination.
  
  Returns:
      A list of namespace tuples that match the criteria. Each tuple represents a
          full namespace path up to `max_depth`.
  
  ???+ example "Examples":
  
      Setting `max_depth=3`. Given the namespaces:
  
      ```python
      # Example if you have the following namespaces:
      # ("a", "b", "c")
      # ("a", "b", "d", "e")
      # ("a", "b", "d", "i")
      # ("a", "b", "f")
      # ("a", "c", "f")
      store.list_namespaces(prefix=("a", "b"), max_depth=3)
      # [("a", "b", "c"), ("a", "b", "d"), ("a", "b", "f")]
      ```
*类型提示*: {'prefix': "tuple[typing.Union[str, typing.Literal['*']], ...] | None", 'suffix': "tuple[typing.Union[str, typing.Literal['*']], ...] | None", 'max_depth': 'int | None', 'limit': "<class 'int'>", 'offset': "<class 'int'>", 'return': 'list[tuple[str, ...]]'}
##### `put(self, namespace: 'tuple[str, ...]', key: 'str', value: 'dict[str, Any]', index: 'Literal[False] | list[str] | None' = None, *, ttl: 'float | None | NotProvided' = NOT_GIVEN) -> 'None'`
  Store or update an item in the store.
  
  Args:
      namespace: Hierarchical path for the item, represented as a tuple of strings.
          Example: `("documents", "user123")`
      key: Unique identifier within the namespace. Together with namespace forms
          the complete path to the item.
      value: Dictionary containing the item's data. Must contain string keys
          and JSON-serializable values.
      index: Controls how the item's fields are indexed for search:
  
          - None (default): Use `fields` you configured when creating the store (if any)
              If you do not initialize the store with indexing capabilities,
              the `index` parameter will be ignored
          - False: Disable indexing for this item
          - `list[str]`: List of field paths to index, supporting:
              - Nested fields: `"metadata.title"`
              - Array access: `"chapters[*].content"` (each indexed separately)
              - Specific indices: `"authors[0].name"`
      ttl: Time to live in minutes. Support for this argument depends on your store adapter.
          If specified, the item will expire after this many minutes from when it was last accessed.
          None means no expiration. Expired runs will be deleted opportunistically.
          By default, the expiration timer refreshes on both read operations (get/search)
          and write operations (put/update), whenever the item is included in the operation.
  
  Note:
      Indexing support depends on your store implementation.
      If you do not initialize the store with indexing capabilities,
      the `index` parameter will be ignored.
  
      Similarly, TTL support depends on the specific store implementation.
      Some implementations may not support expiration of items.
  
  ???+ example "Examples"
  
      Store item. Indexing depends on how you configure the store:
  
      ```python
      store.put(("docs",), "report", {"memory": "Will likes ai"})
      ```
  
      Do not index item for semantic search. Still accessible through `get()`
      and `search()` operations but won't have a vector representation.
  
      ```python
      store.put(("docs",), "report", {"memory": "Will likes ai"}, index=False)
      ```
  
      Index specific fields for search:
  
      ```python
      store.put(("docs",), "report", {"memory": "Will likes ai"}, index=["memory"])
      ```
*类型提示*: {'namespace': 'tuple[str, ...]', 'key': "<class 'str'>", 'value': 'dict[str, typing.Any]', 'index': 'typing.Union[typing.Literal[False], list[str], NoneType]', 'ttl': 'float | None | langgraph.store.base.NotProvided', 'return': "<class 'NoneType'>"}
##### `search(self, namespace_prefix: 'tuple[str, ...]', /, *, query: 'str | None' = None, filter: 'dict[str, Any] | None' = None, limit: 'int' = 10, offset: 'int' = 0, refresh_ttl: 'bool | None' = None) -> 'list[SearchItem]'`
  Search for items within a namespace prefix.
  
  Args:
      namespace_prefix: Hierarchical path prefix to search within.
      query: Optional query for natural language search.
      filter: Key-value pairs to filter results.
      limit: Maximum number of items to return.
      offset: Number of items to skip before returning results.
      refresh_ttl: Whether to refresh TTLs for the returned items.
          If no TTL is specified, this argument is ignored.
  
  Returns:
      List of items matching the search criteria.
  
  ???+ example "Examples"
  
      Basic filtering:
  
      ```python
      # Search for documents with specific metadata
      results = store.search(
          ("docs",),
          filter={"type": "article", "status": "published"}
      )
      ```
  
      Natural language search (requires vector store implementation):
  
      ```python
      # Initialize store with embedding configuration
      store = YourStore( # e.g., InMemoryStore, AsyncPostgresStore
          index={
              "dims": 1536,  # embedding dimensions
              "embed": your_embedding_function,  # function to create embeddings
              "fields": ["text"]  # fields to embed. Defaults to ["$"]
          }
      )
  
      # Search for semantically similar documents
  
      results = store.search(
          ("docs",),
          query="machine learning applications in healthcare",
          filter={"type": "research_paper"},
          limit=5
      )
      ```
  
      !!! note
  
          Natural language search support depends on your store implementation
          and requires proper embedding configuration.
*类型提示*: {'namespace_prefix': 'tuple[str, ...]', 'query': 'str | None', 'filter': 'dict[str, typing.Any] | None', 'limit': "<class 'int'>", 'offset': "<class 'int'>", 'refresh_ttl': 'bool | None', 'return': 'list[langgraph.store.base.SearchItem]'}

######## 类: `GetOp`(tuple)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/__init__.py`

**描述**:
  Operation to retrieve a specific item by its namespace and key.
  
  This operation allows precise retrieval of stored items using their full path
  (namespace) and unique identifier (key) combination.
  
  ???+ example "Examples"
  
      Basic item retrieval:
  
      ```python
      GetOp(namespace=("users", "profiles"), key="user123")
      GetOp(namespace=("cache", "embeddings"), key="doc456")
      ```

**属性**:
- `count`: method_descriptor
- `index`: method_descriptor
- `key`: _tuplegetter
- `namespace`: _tuplegetter
- `refresh_ttl`: _tuplegetter

######## 类: `IndexConfig`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/__init__.py`

**描述**:
  Configuration for indexing documents for semantic search in the store.
  
  If not provided to the store, the store will not support vector search.
  In that case, all `index` arguments to `put()` and `aput()` operations will be ignored.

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

######## 类: `InvalidNamespaceError`(ValueError)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/__init__.py`

**描述**:
Provided namespace is invalid.

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

######## 类: `Item`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/__init__.py`

**描述**:
  Represents a stored item with metadata.
  
  Args:
      value: The stored data as a dictionary. Keys are filterable.
      key: Unique identifier within the namespace.
      namespace: Hierarchical path defining the collection in which this document resides.
          Represented as a tuple of strings, allowing for nested categorization.
          For example: `("documents", 'user123')`
      created_at: Timestamp of item creation.
      updated_at: Timestamp of last update.

**属性**:
- `created_at`: member_descriptor
- `key`: member_descriptor
- `namespace`: member_descriptor
- `updated_at`: member_descriptor
- `value`: member_descriptor

**方法**:
##### `dict(self) -> 'dict'`
*类型提示*: {'return': "<class 'dict'>"}

######## 类: `ListNamespacesOp`(tuple)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/__init__.py`

**描述**:
  Operation to list and filter namespaces in the store.
  
  This operation allows exploring the organization of data, finding specific
  collections, and navigating the namespace hierarchy.
  
  ???+ example "Examples"
  
      List all namespaces under the `"documents"` path:
  
      ```python
      ListNamespacesOp(
          match_conditions=(MatchCondition(match_type="prefix", path=("documents",)),),
          max_depth=2
      )
      ```
  
      List all namespaces that end with `"v1"`:
  
      ```python
      ListNamespacesOp(
          match_conditions=(MatchCondition(match_type="suffix", path=("v1",)),),
          limit=50
      )
      ```

**属性**:
- `count`: method_descriptor
- `index`: method_descriptor
- `limit`: _tuplegetter
- `match_conditions`: _tuplegetter
- `max_depth`: _tuplegetter
- `offset`: _tuplegetter

######## 类: `MatchCondition`(tuple)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/__init__.py`

**描述**:
  Represents a pattern for matching namespaces in the store.
  
  This class combines a match type (prefix or suffix) with a namespace path
  pattern that can include wildcards to flexibly match different namespace
  hierarchies.
  
  ???+ example "Examples"
  
      Prefix matching:
  
      ```python
      MatchCondition(match_type="prefix", path=("users", "profiles"))
      ```
  
      Suffix matching with wildcard:
  
      ```python
      MatchCondition(match_type="suffix", path=("cache", "*"))
      ```
  
      Simple suffix matching:
  
      ```python
      MatchCondition(match_type="suffix", path=("v1",))
      ```

**属性**:
- `count`: method_descriptor
- `index`: method_descriptor
- `match_type`: _tuplegetter
- `path`: _tuplegetter

######## 类: `NotProvided`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/__init__.py`

**描述**:
Sentinel singleton.

######## 类: `PutOp`(tuple)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/__init__.py`

**描述**:
  Operation to store, update, or delete an item in the store.
  
  This class represents a single operation to modify the store's contents,
  whether adding new items, updating existing ones, or removing them.

**属性**:
- `count`: method_descriptor
- `index`: _tuplegetter
- `key`: _tuplegetter
- `namespace`: _tuplegetter
- `ttl`: _tuplegetter
- `value`: _tuplegetter

######## 类: `SearchItem`(Item)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/__init__.py`

**描述**:
Represents an item returned from a search operation with additional metadata.

**属性**:
- `created_at`: member_descriptor
- `key`: member_descriptor
- `namespace`: member_descriptor
- `score`: member_descriptor
- `updated_at`: member_descriptor
- `value`: member_descriptor

**方法**:
##### `dict(self) -> 'dict'`
*类型提示*: {'return': "<class 'dict'>"}

######## 类: `SearchOp`(tuple)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/__init__.py`

**描述**:
  Operation to search for items within a specified namespace hierarchy.
  
  This operation supports both structured filtering and natural language search
  within a given namespace prefix. It provides pagination through limit and offset
  parameters.
  
  !!! note
  
      Natural language search support depends on your store implementation.
  
  ???+ example "Examples"
  
      Search with filters and pagination:
  
      ```python
      SearchOp(
          namespace_prefix=("documents",),
          filter={"type": "report", "status": "active"},
          limit=5,
          offset=10
      )
      ```
  
      Natural language search:
  
      ```python
      SearchOp(
          namespace_prefix=("users", "content"),
          query="technical documentation about APIs",
          limit=20
      )
      ```

**属性**:
- `count`: method_descriptor
- `filter`: _tuplegetter
- `index`: method_descriptor
- `limit`: _tuplegetter
- `namespace_prefix`: _tuplegetter
- `offset`: _tuplegetter
- `query`: _tuplegetter
- `refresh_ttl`: _tuplegetter

######## 类: `TTLConfig`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/__init__.py`

**描述**:
Configuration for TTL (time-to-live) behavior in the store.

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
######## 函数: `ensure_embeddings`
**签名**: `ensure_embeddings(embed: 'Embeddings | EmbeddingsFunc | AEmbeddingsFunc | str | None') -> 'Embeddings'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/embed.py`

**描述**:
  Ensure that an embedding function conforms to LangChain's Embeddings interface.
  
  This function wraps arbitrary embedding functions to make them compatible with
  LangChain's Embeddings interface. It handles both synchronous and asynchronous
  functions.
  
  Args:
      embed: Either an existing Embeddings instance, or a function that converts
          text to embeddings. If the function is async, it will be used for both
          sync and async operations.
  
  Returns:
      An Embeddings instance that wraps the provided function(s).
  
  ??? example "Examples"
  
      Wrap a synchronous embedding function:
  
      ```python
      def my_embed_fn(texts):
          return [[0.1, 0.2] for _ in texts]
  
      embeddings = ensure_embeddings(my_embed_fn)
      result = embeddings.embed_query("hello")  # Returns [0.1, 0.2]
      ```
  
      Wrap an asynchronous embedding function:
  
      ```python
      async def my_async_fn(texts):
          return [[0.1, 0.2] for _ in texts]
  
      embeddings = ensure_embeddings(my_async_fn)
      result = await embeddings.aembed_query("hello")  # Returns [0.1, 0.2]
      ```
  
      Initialize embeddings using a provider string:
  
      ```python
      # Requires langchain>=0.3.9 and langgraph-checkpoint>=2.0.11
      embeddings = ensure_embeddings("openai:text-embedding-3-small")
      result = embeddings.embed_query("hello")
      ```

**类型提示**:
- `embed`: langchain_core.embeddings.embeddings.Embeddings | collections.abc.Callable[[collections.abc.Sequence[str]], list[list[float]]] | collections.abc.Callable[[collections.abc.Sequence[str]], collections.abc.Awaitable[list[list[float]]]] | str | None
- `return`: <class 'langchain_core.embeddings.embeddings.Embeddings'>

######## 函数: `get_text_at_path`
**签名**: `get_text_at_path(obj: 'Any', path: 'str | list[str]') -> 'list[str]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/embed.py`

**描述**:
  Extract text from an object using a path expression or pre-tokenized path.
  
  Args:
      obj: The object to extract text from
      path: Either a path string or pre-tokenized path list.
  
  !!! info "Path types handled"
      - Simple paths: "field1.field2"
      - Array indexing: "[0]", "[*]", "[-1]"
      - Wildcards: "*"
      - Multi-field selection: "{field1,field2}"
      - Nested paths in multi-field: "{field1,nested.field2}"

**类型提示**:
- `obj`: typing.Any
- `path`: str | list[str]
- `return`: list[str]

######## 函数: `tokenize_path`
**签名**: `tokenize_path(path: 'str') -> 'list[str]'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/store/base/embed.py`

**描述**:
  Tokenize a path into components.
  
  !!! info "Types handled"
      - Simple paths: "field1.field2"
      - Array indexing: "[0]", "[*]", "[-1]"
      - Wildcards: "*"
      - Multi-field selection: "{field1,field2}"

**类型提示**:
- `path`: <class 'str'>
- `return`: list[str]


## 常量
- `NOT_PROVIDED` (NotProvided): NOT_GIVEN
#### 模块: `langgraph.types`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/types.py`


## 类
###### 类: `CacheKey`(tuple)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/types.py`

**描述**:
Cache key for a task.

**属性**:
- `count`: method_descriptor
- `index`: method_descriptor
- `key`: _tuplegetter
- `ns`: _tuplegetter
- `ttl`: _tuplegetter

###### 类: `CachePolicy`(Generic)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/types.py`

**描述**:
Configuration for caching nodes.

**属性**:
- `key_func`: member_descriptor
- `ttl`: member_descriptor

###### 类: `Command`(Generic, ToolOutputMixin)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/types.py`

**描述**:
  One or more commands to update the graph's state and send messages to nodes.
  
  Args:
      graph: Graph to send the command to. Supported values are:
  
          - `None`: the current graph
          - `Command.PARENT`: closest parent graph
      update: Update to apply to the graph's state.
      resume: Value to resume execution with. To be used together with [`interrupt()`][langgraph.types.interrupt].
          Can be one of the following:
  
          - Mapping of interrupt ids to resume values
          - A single value with which to resume the next interrupt
      goto: Can be one of the following:
  
          - Name of the node to navigate to next (any node that belongs to the specified `graph`)
          - Sequence of node names to navigate to next
          - `Send` object (to execute a node with the input provided)
          - Sequence of `Send` objects

**属性**:
- `PARENT`: str
- `goto`: member_descriptor
- `graph`: member_descriptor
- `resume`: member_descriptor
- `update`: member_descriptor

###### 类: `Interrupt`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/types.py`

**描述**:
  Information about an interrupt that occurred in a node.
  
  !!! version-added "Added in version 0.2.24"
  
  !!! version-changed "Changed in version v0.4.0"
      * `interrupt_id` was introduced as a property
  
  !!! version-changed "Changed in version v0.6.0"
  
      The following attributes have been removed:
  
      * `ns`
      * `when`
      * `resumable`
      * `interrupt_id`, deprecated in favor of `id`

**属性**:
- `id`: member_descriptor
- `value`: member_descriptor

**特性 (Properties)**:
- `interrupt_id`

**方法**:
##### `from_ns(value: 'Any', ns: 'str') -> 'Interrupt'`
*类型提示*: {'value': 'typing.Any', 'ns': "<class 'str'>", 'return': "<class 'langgraph.types.Interrupt'>"}

###### 类: `Overwrite`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/types.py`

**描述**:
  Bypass a reducer and write the wrapped value directly to a `BinaryOperatorAggregate` channel.
  
  Receiving multiple `Overwrite` values for the same channel in a single super-step
  will raise an `InvalidUpdateError`.
  
  !!! example
  
      ```python
      from typing import Annotated
      import operator
      from langgraph.graph import StateGraph
      from langgraph.types import Overwrite
  
      class State(TypedDict):
          messages: Annotated[list, operator.add]
  
      def node_a(state: TypedDict):
          # Normal update: uses the reducer (operator.add)
          return {"messages": ["a"]}
  
      def node_b(state: State):
          # Overwrite: bypasses the reducer and replaces the entire value
          return {"messages": Overwrite(value=["b"])}
  
      builder = StateGraph(State)
      builder.add_node("node_a", node_a)
      builder.add_node("node_b", node_b)
      builder.set_entry_point("node_a")
      builder.add_edge("node_a", "node_b")
      graph = builder.compile()
  
      # Without Overwrite in node_b, messages would be ["START", "a", "b"]
      # With Overwrite, messages is just ["b"]
      result = graph.invoke({"messages": ["START"]})
      assert result == {"messages": ["b"]}
      ```

**属性**:
- `value`: member_descriptor

###### 类: `PregelExecutableTask`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/types.py`

**描述**:
PregelExecutableTask(name: 'str', input: 'Any', proc: 'Runnable', writes: 'deque[tuple[str, Any]]', config: 'RunnableConfig', triggers: 'Sequence[str]', retry_policy: 'Sequence[RetryPolicy]', cache_key: 'CacheKey | None', id: 'str', path: 'tuple[str | int | tuple, ...]', writers: 'Sequence[Runnable]' = (), subgraphs: 'Sequence[PregelProtocol]' = ())

**属性**:
- `cache_key`: member_descriptor
- `config`: member_descriptor
- `id`: member_descriptor
- `input`: member_descriptor
- `name`: member_descriptor
- `path`: member_descriptor
- `proc`: member_descriptor
- `retry_policy`: member_descriptor
- `subgraphs`: member_descriptor
- `triggers`: member_descriptor
- `writers`: member_descriptor
- `writes`: member_descriptor

###### 类: `PregelTask`(tuple)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/types.py`

**描述**:
A Pregel task.

**属性**:
- `count`: method_descriptor
- `error`: _tuplegetter
- `id`: _tuplegetter
- `index`: method_descriptor
- `interrupts`: _tuplegetter
- `name`: _tuplegetter
- `path`: _tuplegetter
- `result`: _tuplegetter
- `state`: _tuplegetter

###### 类: `RetryPolicy`(tuple)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/types.py`

**描述**:
  Configuration for retrying nodes.
  
  !!! version-added "Added in version 0.2.24"

**属性**:
- `backoff_factor`: _tuplegetter
- `count`: method_descriptor
- `index`: method_descriptor
- `initial_interval`: _tuplegetter
- `jitter`: _tuplegetter
- `max_attempts`: _tuplegetter
- `max_interval`: _tuplegetter
- `retry_on`: _tuplegetter

###### 类: `Send`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/types.py`

**描述**:
  A message or packet to send to a specific node in the graph.
  
  The `Send` class is used within a `StateGraph`'s conditional edges to
  dynamically invoke a node with a custom state at the next step.
  
  Importantly, the sent state can differ from the core graph's state,
  allowing for flexible and dynamic workflow management.
  
  One such example is a "map-reduce" workflow where your graph invokes
  the same node multiple times in parallel with different states,
  before aggregating the results back into the main graph's state.
  
  Attributes:
      node (str): The name of the target node to send the message to.
      arg (Any): The state or message to send to the target node.
  
  !!! example
  
      ```python
      from typing import Annotated
      from langgraph.types import Send
      from langgraph.graph import END, START
      from langgraph.graph import StateGraph
      import operator
  
      class OverallState(TypedDict):
          subjects: list[str]
          jokes: Annotated[list[str], operator.add]
  
      def continue_to_jokes(state: OverallState):
          return [Send("generate_joke", {"subject": s}) for s in state["subjects"]]
  
      builder = StateGraph(OverallState)
      builder.add_node("generate_joke", lambda state: {"jokes": [f"Joke about {state['subject']}"]})
      builder.add_conditional_edges(START, continue_to_jokes)
      builder.add_edge("generate_joke", END)
      graph = builder.compile()
  
      # Invoking with two subjects results in a generated joke for each
      graph.invoke({"subjects": ["cats", "dogs"]})
      # {'subjects': ['cats', 'dogs'], 'jokes': ['Joke about cats', 'Joke about dogs']}
      ```

**属性**:
- `arg`: member_descriptor
- `node`: member_descriptor

###### 类: `StateSnapshot`(tuple)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/types.py`

**描述**:
Snapshot of the state of the graph at the beginning of a step.

**属性**:
- `config`: _tuplegetter
- `count`: method_descriptor
- `created_at`: _tuplegetter
- `index`: method_descriptor
- `interrupts`: _tuplegetter
- `metadata`: _tuplegetter
- `next`: _tuplegetter
- `parent_config`: _tuplegetter
- `tasks`: _tuplegetter
- `values`: _tuplegetter

###### 类: `StateUpdate`(tuple)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/types.py`

**描述**:
StateUpdate(values, as_node, task_id)

**属性**:
- `as_node`: _tuplegetter
- `count`: method_descriptor
- `index`: method_descriptor
- `task_id`: _tuplegetter
- `values`: _tuplegetter


## 函数
###### 函数: `ensure_valid_checkpointer`
**签名**: `ensure_valid_checkpointer(checkpointer: 'Checkpointer') -> 'Checkpointer'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/types.py`

**类型提示**:
- `checkpointer`: None | bool | langgraph.checkpoint.base.BaseCheckpointSaver
- `return`: None | bool | langgraph.checkpoint.base.BaseCheckpointSaver

###### 函数: `interrupt`
**签名**: `interrupt(value: 'Any') -> 'Any'`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/types.py`

**描述**:
  Interrupt the graph with a resumable exception from within a node.
  
  The `interrupt` function enables human-in-the-loop workflows by pausing graph
  execution and surfacing a value to the client. This value can communicate context
  or request input required to resume execution.
  
  In a given node, the first invocation of this function raises a `GraphInterrupt`
  exception, halting execution. The provided `value` is included with the exception
  and sent to the client executing the graph.
  
  A client resuming the graph must use the [`Command`][langgraph.types.Command]
  primitive to specify a value for the interrupt and continue execution.
  The graph resumes from the start of the node, **re-executing** all logic.
  
  If a node contains multiple `interrupt` calls, LangGraph matches resume values
  to interrupts based on their order in the node. This list of resume values
  is scoped to the specific task executing the node and is not shared across tasks.
  
  To use an `interrupt`, you must enable a checkpointer, as the feature relies
  on persisting the graph state.
  
  !!! example
  
      ```python
      import uuid
      from typing import Optional
      from typing_extensions import TypedDict
  
      from langgraph.checkpoint.memory import InMemorySaver
      from langgraph.constants import START
      from langgraph.graph import StateGraph
      from langgraph.types import interrupt, Command
  
  
      class State(TypedDict):
          """The graph state."""
  
          foo: str
          human_value: Optional[str]
          """Human value will be updated using an interrupt."""
  
  
      def node(state: State):
          answer = interrupt(
              # This value will be sent to the client
              # as part of the interrupt information.
              "what is your age?"
          )
          print(f"> Received an input from the interrupt: {answer}")
          return {"human_value": answer}
  
  
      builder = StateGraph(State)
      builder.add_node("node", node)
      builder.add_edge(START, "node")
  
      # A checkpointer must be enabled for interrupts to work!
      checkpointer = InMemorySaver()
      graph = builder.compile(checkpointer=checkpointer)
  
      config = {
          "configurable": {
              "thread_id": uuid.uuid4(),
          }
      }
  
      for chunk in graph.stream({"foo": "abc"}, config):
          print(chunk)
  
      # > {'__interrupt__': (Interrupt(value='what is your age?', id='45fda8478b2ef754419799e10992af06'),)}
  
      command = Command(resume="some input from a human!!!")
  
      for chunk in graph.stream(Command(resume="some input from a human!!!"), config):
          print(chunk)
  
      # > Received an input from the interrupt: some input from a human!!!
      # > {'node': {'human_value': 'some input from a human!!!'}}
      ```
  
  Args:
      value: The value to surface to the client when the graph is interrupted.
  
  Returns:
      Any: On subsequent invocations within the same node (same task to be precise), returns the value provided during the first invocation
  
  Raises:
      GraphInterrupt: On the first invocation within the node, halts execution and surfaces the provided value to the client.

**类型提示**:
- `value`: typing.Any
- `return`: typing.Any


## 常量
- `KeyFuncT` (TypeVar): ~KeyFuncT
- `N` (TypeVar): ~N
#### 模块: `langgraph.typing`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/typing.py`


## 常量
- `ContextT` (TypeVar): ~ContextT
- `ContextT_contra` (TypeVar): -ContextT_contra
- `InputT` (TypeVar): ~InputT
- `NodeInputT` (TypeVar): ~NodeInputT
- `NodeInputT_contra` (TypeVar): -NodeInputT_contra
- `OutputT` (TypeVar): ~OutputT
- `StateT` (TypeVar): ~StateT
- `StateT_co` (TypeVar): +StateT_co
- `StateT_contra` (TypeVar): -StateT_contra
#### 模块: `langgraph.warnings`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/warnings.py`

**描述**:
LangGraph specific warnings.


## 类
###### 类: `LangGraphDeprecatedSinceV05`(LangGraphDeprecationWarning)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/warnings.py`

**描述**:
A specific `LangGraphDeprecationWarning` subclass defining functionality deprecated since LangGraph v0.5.0

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

###### 类: `LangGraphDeprecatedSinceV10`(LangGraphDeprecationWarning)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/warnings.py`

**描述**:
A specific `LangGraphDeprecationWarning` subclass defining functionality deprecated since LangGraph v1.0.0

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

###### 类: `LangGraphDeprecationWarning`(DeprecationWarning)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/langgraph/warnings.py`

**描述**:
  A LangGraph specific deprecation warning.
  
  Attributes:
      message: Description of the warning.
      since: LangGraph version in which the deprecation was introduced.
      expected_removal: LangGraph version in what the corresponding functionality expected to be removed.
  
  Inspired by the Pydantic `PydanticDeprecationWarning` class, which sets a great standard
  for deprecation warnings with clear versioning information.

**属性**:
- `add_note`: method_descriptor
- `args`: getset_descriptor
- `with_traceback`: method_descriptor

