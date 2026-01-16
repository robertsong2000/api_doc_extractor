# DeepAgents

**生成时间**: 2026-01-16T13:53:20.873763

## 目录

1. [deepagents](#deepagents)

---

## 模块: `deepagents`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/__init__.py`

**描述**:
DeepAgents package.


## 子模块
#### 模块: `deepagents.backends`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/__init__.py`

**描述**:
Memory backends for pluggable file storage.


## 子模块
###### 模块: `deepagents.backends.composite`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/composite.py`

**描述**:
CompositeBackend: Route operations to different backends based on path prefix.


## 类
######## 类: `CompositeBackend`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/composite.py`

**方法**:
##### `download_files(self, paths: list[str]) -> list[deepagents.backends.protocol.FileDownloadResponse]`
  Download multiple files, batching by backend for efficiency.
  
  Groups paths by their target backend, calls each backend's download_files
  once with all paths for that backend, then merges results in original order.
  
  Args:
      paths: List of file paths to download.
  
  Returns:
      List of FileDownloadResponse objects, one per input path.
      Response order matches input order.
*类型提示*: {'paths': 'list[str]', 'return': 'list[deepagents.backends.protocol.FileDownloadResponse]'}
##### `edit(self, file_path: str, old_string: str, new_string: str, replace_all: bool = False) -> deepagents.backends.protocol.EditResult`
  Edit a file, routing to appropriate backend.
  
  Args:
      file_path: Absolute file path
      old_string: String to find and replace
      new_string: Replacement string
      replace_all: If True, replace all occurrencesReturns:
      Success message or Command object, or error message on failure.
*类型提示*: {'file_path': "<class 'str'>", 'old_string': "<class 'str'>", 'new_string': "<class 'str'>", 'replace_all': "<class 'bool'>", 'return': "<class 'deepagents.backends.protocol.EditResult'>"}
##### `execute(self, command: str) -> deepagents.backends.protocol.ExecuteResponse`
  Execute a command via the default backend.
  
  Execution is not path-specific, so it always delegates to the default backend.
  The default backend must implement SandboxBackendProtocol for this to work.
  
  Args:
      command: Full shell command string to execute.
  
  Returns:
      ExecuteResponse with combined output, exit code, and truncation flag.
  
  Raises:
      NotImplementedError: If default backend doesn't support execution.
*类型提示*: {'command': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.ExecuteResponse'>"}
##### `glob_info(self, pattern: str, path: str = '/') -> list[deepagents.backends.protocol.FileInfo]`
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `grep_raw(self, pattern: str, path: str | None = None, glob: str | None = None) -> list[deepagents.backends.protocol.GrepMatch] | str`
*类型提示*: {'pattern': "<class 'str'>", 'path': 'str | None', 'glob': 'str | None', 'return': 'list[deepagents.backends.protocol.GrepMatch] | str'}
##### `ls_info(self, path: str) -> list[deepagents.backends.protocol.FileInfo]`
  List files and directories in the specified directory (non-recursive).
  
  Args:
      path: Absolute path to directory.
  
  Returns:
      List of FileInfo-like dicts with route prefixes added, for files and directories directly in the directory.
      Directories have a trailing / in their path and is_dir=True.
*类型提示*: {'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `read(self, file_path: str, offset: int = 0, limit: int = 2000) -> str`
  Read file content, routing to appropriate backend.
  
  Args:
      file_path: Absolute file path
      offset: Line offset to start reading from (0-indexed)
      limit: Maximum number of lines to readReturns:
      Formatted file content with line numbers, or error message.
*类型提示*: {'file_path': "<class 'str'>", 'offset': "<class 'int'>", 'limit': "<class 'int'>", 'return': "<class 'str'>"}
##### `upload_files(self, files: list[tuple[str, bytes]]) -> list[deepagents.backends.protocol.FileUploadResponse]`
  Upload multiple files, batching by backend for efficiency.
  
  Groups files by their target backend, calls each backend's upload_files
  once with all files for that backend, then merges results in original order.
  
  Args:
      files: List of (path, content) tuples to upload.
  
  Returns:
      List of FileUploadResponse objects, one per input file.
      Response order matches input order.
*类型提示*: {'files': 'list[tuple[str, bytes]]', 'return': 'list[deepagents.backends.protocol.FileUploadResponse]'}
##### `write(self, file_path: str, content: str) -> deepagents.backends.protocol.WriteResult`
  Create a new file, routing to appropriate backend.
  
  Args:
      file_path: Absolute file path
      content: File content as a stringReturns:
      Success message or Command object, or error if file already exists.
*类型提示*: {'file_path': "<class 'str'>", 'content': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.WriteResult'>"}

###### 模块: `deepagents.backends.filesystem`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/filesystem.py`

**描述**:
  FilesystemBackend: Read and write files directly from the filesystem.
  
  Security and search upgrades:
  - Secure path resolution with root containment when in virtual_mode (sandboxed to cwd)
  - Prevent symlink-following on file I/O using O_NOFOLLOW when available
  - Ripgrep-powered grep with JSON parsing, plus Python fallback with regex
    and optional glob include filtering, while preserving virtual path behavior


## 类
######## 类: `FilesystemBackend`(BackendProtocol)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/filesystem.py`

**描述**:
  Backend that reads and writes files directly from the filesystem.
  
  Files are accessed using their actual filesystem paths. Relative paths are
  resolved relative to the current working directory. Content is read/written
  as plain text, and metadata (timestamps) are derived from filesystem stats.

**方法**:
##### `download_files(self, paths: list[str]) -> list[deepagents.backends.protocol.FileDownloadResponse]`
  Download multiple files from the filesystem.
  
  Args:
      paths: List of file paths to download.
  
  Returns:
      List of FileDownloadResponse objects, one per input path.
*类型提示*: {'paths': 'list[str]', 'return': 'list[deepagents.backends.protocol.FileDownloadResponse]'}
##### `edit(self, file_path: str, old_string: str, new_string: str, replace_all: bool = False) -> deepagents.backends.protocol.EditResult`
  Edit a file by replacing string occurrences.
  Returns EditResult. External storage sets files_update=None.
*类型提示*: {'file_path': "<class 'str'>", 'old_string': "<class 'str'>", 'new_string': "<class 'str'>", 'replace_all': "<class 'bool'>", 'return': "<class 'deepagents.backends.protocol.EditResult'>"}
##### `glob_info(self, pattern: str, path: str = '/') -> list[deepagents.backends.protocol.FileInfo]`
Structured glob matching returning FileInfo dicts.
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `grep_raw(self, pattern: str, path: str | None = None, glob: str | None = None) -> list[deepagents.backends.protocol.GrepMatch] | str`
Structured search results or error string for invalid input.
*类型提示*: {'pattern': "<class 'str'>", 'path': 'str | None', 'glob': 'str | None', 'return': 'list[deepagents.backends.protocol.GrepMatch] | str'}
##### `ls_info(self, path: str) -> list[deepagents.backends.protocol.FileInfo]`
  List files and directories in the specified directory (non-recursive).
  
  Args:
      path: Absolute directory path to list files from.
  
  Returns:
      List of FileInfo-like dicts for files and directories directly in the directory.
      Directories have a trailing / in their path and is_dir=True.
*类型提示*: {'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `read(self, file_path: str, offset: int = 0, limit: int = 2000) -> str`
  Read file content with line numbers.
  
  Args:
      file_path: Absolute or relative file path
      offset: Line offset to start reading from (0-indexed)
      limit: Maximum number of lines to readReturns:
      Formatted file content with line numbers, or error message.
*类型提示*: {'file_path': "<class 'str'>", 'offset': "<class 'int'>", 'limit': "<class 'int'>", 'return': "<class 'str'>"}
##### `upload_files(self, files: list[tuple[str, bytes]]) -> list[deepagents.backends.protocol.FileUploadResponse]`
  Upload multiple files to the filesystem.
  
  Args:
      files: List of (path, content) tuples where content is bytes.
  
  Returns:
      List of FileUploadResponse objects, one per input file.
      Response order matches input order.
*类型提示*: {'files': 'list[tuple[str, bytes]]', 'return': 'list[deepagents.backends.protocol.FileUploadResponse]'}
##### `write(self, file_path: str, content: str) -> deepagents.backends.protocol.WriteResult`
  Create a new file with content.
  Returns WriteResult. External storage sets files_update=None.
*类型提示*: {'file_path': "<class 'str'>", 'content': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.WriteResult'>"}

###### 模块: `deepagents.backends.protocol`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/protocol.py`

**描述**:
  Protocol definition for pluggable memory backends.
  
  This module defines the BackendProtocol that all backend implementations
  must follow. Backends can store files in different locations (state, filesystem,
  database, etc.) and provide a uniform interface for file operations.


## 类
######## 类: `BackendProtocol`(Protocol)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/protocol.py`

**描述**:
  Protocol for pluggable memory backends (single, unified).
  
  Backends can store files in different locations (state, filesystem, database, etc.)
  and provide a uniform interface for file operations.
  
  All file data is represented as dicts with the following structure:
  {
      "content": list[str], # Lines of text content
      "created_at": str, # ISO format timestamp
      "modified_at": str, # ISO format timestamp
  }

**方法**:
##### `download_files(self, paths: list[str]) -> list[deepagents.backends.protocol.FileDownloadResponse]`
  Download multiple files from the sandbox.
  
  This API is designed to allow developers to use it either directly or
  by exposing it to LLMs via custom tools.
  
  Args:
      paths: List of file paths to download.
  
  Returns:
      List of FileDownloadResponse objects, one per input path.
      Response order matches input order (response[i] for paths[i]).
      Check the error field to determine success/failure per file.
*类型提示*: {'paths': 'list[str]', 'return': 'list[deepagents.backends.protocol.FileDownloadResponse]'}
##### `edit(self, file_path: str, old_string: str, new_string: str, replace_all: bool = False) -> deepagents.backends.protocol.EditResult`
Edit a file by replacing string occurrences. Returns EditResult.
*类型提示*: {'file_path': "<class 'str'>", 'old_string': "<class 'str'>", 'new_string': "<class 'str'>", 'replace_all': "<class 'bool'>", 'return': "<class 'deepagents.backends.protocol.EditResult'>"}
##### `glob_info(self, pattern: str, path: str = '/') -> list['FileInfo']`
Structured glob matching returning FileInfo dicts.
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `grep_raw(self, pattern: str, path: str | None = None, glob: str | None = None) -> list['GrepMatch'] | str`
Structured search results or error string for invalid input.
*类型提示*: {'pattern': "<class 'str'>", 'path': 'str | None', 'glob': 'str | None', 'return': 'list[deepagents.backends.protocol.GrepMatch] | str'}
##### `ls_info(self, path: str) -> list['FileInfo']`
Structured listing with file metadata.
*类型提示*: {'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `read(self, file_path: str, offset: int = 0, limit: int = 2000) -> str`
Read file content with line numbers or an error string.
*类型提示*: {'file_path': "<class 'str'>", 'offset': "<class 'int'>", 'limit': "<class 'int'>", 'return': "<class 'str'>"}
##### `upload_files(self, files: list[tuple[str, bytes]]) -> list[deepagents.backends.protocol.FileUploadResponse]`
  Upload multiple files to the sandbox.
  
  This API is designed to allow developers to use it either directly or
  by exposing it to LLMs via custom tools.
  
  Args:
      files: List of (path, content) tuples to upload.
  
  Returns:
      List of FileUploadResponse objects, one per input file.
      Response order matches input order (response[i] for files[i]).
      Check the error field to determine success/failure per file.
  
  Examples:
      ```python
      responses = sandbox.upload_files(
          [
              ("/app/config.json", b"{...}"),
              ("/app/data.txt", b"content"),
          ]
      )
      ```
*类型提示*: {'files': 'list[tuple[str, bytes]]', 'return': 'list[deepagents.backends.protocol.FileUploadResponse]'}
##### `write(self, file_path: str, content: str) -> deepagents.backends.protocol.WriteResult`
Create a new file. Returns WriteResult; error populated on failure.
*类型提示*: {'file_path': "<class 'str'>", 'content': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.WriteResult'>"}

######## 类: `EditResult`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/protocol.py`

**描述**:
  Result from backend edit operations.
  
  Attributes:
      error: Error message on failure, None on success.
      path: Absolute path of edited file, None on failure.
      files_update: State update dict for checkpoint backends, None for external storage.
          Checkpoint backends populate this with {file_path: file_data} for LangGraph state.
          External backends set None (already persisted to disk/S3/database/etc).
      occurrences: Number of replacements made, None on failure.
  
  Examples:
      >>> # Checkpoint storage
      >>> EditResult(path="/f.txt", files_update={"/f.txt": {...}}, occurrences=1)
      >>> # External storage
      >>> EditResult(path="/f.txt", files_update=None, occurrences=2)
      >>> # Error
      >>> EditResult(error="File not found")

**属性**:
- `error`: NoneType
- `files_update`: NoneType
- `occurrences`: NoneType
- `path`: NoneType

######## 类: `ExecuteResponse`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/protocol.py`

**描述**:
  Result of code execution.
  
  Simplified schema optimized for LLM consumption.

**属性**:
- `exit_code`: NoneType
- `truncated`: bool

######## 类: `FileDownloadResponse`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/protocol.py`

**描述**:
  Result of a single file download operation.
  
  The response is designed to allow partial success in batch operations.
  The errors are standardized using FileOperationError literals
  for certain recoverable conditions for use cases that involve
  LLMs performing file operations.
  
  Attributes:
      path: The file path that was requested. Included for easy correlation
          when processing batch results, especially useful for error messages.
      content: File contents as bytes on success, None on failure.
      error: Standardized error code on failure, None on success.
          Uses FileOperationError literal for structured, LLM-actionable error reporting.
  
  Examples:
      >>> # Success
      >>> FileDownloadResponse(path="/app/config.json", content=b"{...}", error=None)
      >>> # Failure
      >>> FileDownloadResponse(path="/wrong/path.txt", content=None, error="file_not_found")

**属性**:
- `content`: NoneType
- `error`: NoneType

######## 类: `FileInfo`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/protocol.py`

**描述**:
  Structured file listing info.
  
  Minimal contract used across backends. Only "path" is required.
  Other fields are best-effort and may be absent depending on backend.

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

######## 类: `FileUploadResponse`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/protocol.py`

**描述**:
  Result of a single file upload operation.
  
  The response is designed to allow partial success in batch operations.
  The errors are standardized using FileOperationError literals
  for certain recoverable conditions for use cases that involve
  LLMs performing file operations.
  
  Attributes:
      path: The file path that was requested. Included for easy correlation
          when processing batch results and for clear error messages.
      error: Standardized error code on failure, None on success.
          Uses FileOperationError literal for structured, LLM-actionable error reporting.
  
  Examples:
      >>> # Success
      >>> FileUploadResponse(path="/app/data.txt", error=None)
      >>> # Failure
      >>> FileUploadResponse(path="/readonly/file.txt", error="permission_denied")

**属性**:
- `error`: NoneType

######## 类: `GrepMatch`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/protocol.py`

**描述**:
Structured grep match entry.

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

######## 类: `SandboxBackendProtocol`(BackendProtocol, Protocol)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/protocol.py`

**描述**:
  Protocol for sandboxed backends with isolated runtime.
  
  Sandboxed backends run in isolated environments (e.g., separate processes,
  containers) and communicate via defined interfaces.

**特性 (Properties)**:
- `id` - Unique identifier for the sandbox backend instance.

**方法**:
##### `download_files(self, paths: list[str]) -> list[deepagents.backends.protocol.FileDownloadResponse]`
  Download multiple files from the sandbox.
  
  This API is designed to allow developers to use it either directly or
  by exposing it to LLMs via custom tools.
  
  Args:
      paths: List of file paths to download.
  
  Returns:
      List of FileDownloadResponse objects, one per input path.
      Response order matches input order (response[i] for paths[i]).
      Check the error field to determine success/failure per file.
*类型提示*: {'paths': 'list[str]', 'return': 'list[deepagents.backends.protocol.FileDownloadResponse]'}
##### `edit(self, file_path: str, old_string: str, new_string: str, replace_all: bool = False) -> deepagents.backends.protocol.EditResult`
Edit a file by replacing string occurrences. Returns EditResult.
*类型提示*: {'file_path': "<class 'str'>", 'old_string': "<class 'str'>", 'new_string': "<class 'str'>", 'replace_all': "<class 'bool'>", 'return': "<class 'deepagents.backends.protocol.EditResult'>"}
##### `execute(self, command: str) -> deepagents.backends.protocol.ExecuteResponse`
  Execute a command in the process.
  
  Simplified interface optimized for LLM consumption.
  
  Args:
      command: Full shell command string to execute.
  
  Returns:
      ExecuteResponse with combined output, exit code, optional signal, and truncation flag.
*类型提示*: {'command': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.ExecuteResponse'>"}
##### `glob_info(self, pattern: str, path: str = '/') -> list['FileInfo']`
Structured glob matching returning FileInfo dicts.
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `grep_raw(self, pattern: str, path: str | None = None, glob: str | None = None) -> list['GrepMatch'] | str`
Structured search results or error string for invalid input.
*类型提示*: {'pattern': "<class 'str'>", 'path': 'str | None', 'glob': 'str | None', 'return': 'list[deepagents.backends.protocol.GrepMatch] | str'}
##### `ls_info(self, path: str) -> list['FileInfo']`
Structured listing with file metadata.
*类型提示*: {'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `read(self, file_path: str, offset: int = 0, limit: int = 2000) -> str`
Read file content with line numbers or an error string.
*类型提示*: {'file_path': "<class 'str'>", 'offset': "<class 'int'>", 'limit': "<class 'int'>", 'return': "<class 'str'>"}
##### `upload_files(self, files: list[tuple[str, bytes]]) -> list[deepagents.backends.protocol.FileUploadResponse]`
  Upload multiple files to the sandbox.
  
  This API is designed to allow developers to use it either directly or
  by exposing it to LLMs via custom tools.
  
  Args:
      files: List of (path, content) tuples to upload.
  
  Returns:
      List of FileUploadResponse objects, one per input file.
      Response order matches input order (response[i] for files[i]).
      Check the error field to determine success/failure per file.
  
  Examples:
      ```python
      responses = sandbox.upload_files(
          [
              ("/app/config.json", b"{...}"),
              ("/app/data.txt", b"content"),
          ]
      )
      ```
*类型提示*: {'files': 'list[tuple[str, bytes]]', 'return': 'list[deepagents.backends.protocol.FileUploadResponse]'}
##### `write(self, file_path: str, content: str) -> deepagents.backends.protocol.WriteResult`
Create a new file. Returns WriteResult; error populated on failure.
*类型提示*: {'file_path': "<class 'str'>", 'content': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.WriteResult'>"}

######## 类: `WriteResult`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/protocol.py`

**描述**:
  Result from backend write operations.
  
  Attributes:
      error: Error message on failure, None on success.
      path: Absolute path of written file, None on failure.
      files_update: State update dict for checkpoint backends, None for external storage.
          Checkpoint backends populate this with {file_path: file_data} for LangGraph state.
          External backends set None (already persisted to disk/S3/database/etc).
  
  Examples:
      >>> # Checkpoint storage
      >>> WriteResult(path="/f.txt", files_update={"/f.txt": {...}})
      >>> # External storage
      >>> WriteResult(path="/f.txt", files_update=None)
      >>> # Error
      >>> WriteResult(error="File exists")

**属性**:
- `error`: NoneType
- `files_update`: NoneType
- `path`: NoneType

###### 模块: `deepagents.backends.sandbox`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/sandbox.py`

**描述**:
  Base sandbox implementation with execute() as the only abstract method.
  
  This module provides a base class that implements all SandboxBackendProtocol
  methods using shell commands executed via execute(). Concrete implementations
  only need to implement the execute() method.


## 类
######## 类: `BaseSandbox`(SandboxBackendProtocol, ABC)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/sandbox.py`

**描述**:
  Base sandbox implementation with execute() as abstract method.
  
  This class provides default implementations for all protocol methods
  using shell commands. Subclasses only need to implement execute().

**特性 (Properties)**:
- `id` - Unique identifier for the sandbox backend.

**方法**:
##### `download_files(self, paths: 'list[str]') -> 'list[FileDownloadResponse]'`
  Download multiple files from the sandbox.
  
  Implementations must support partial success - catch exceptions per-file
  and return errors in FileDownloadResponse objects rather than raising.
*类型提示*: {'paths': 'list[str]', 'return': 'list[deepagents.backends.protocol.FileDownloadResponse]'}
##### `edit(self, file_path: 'str', old_string: 'str', new_string: 'str', replace_all: 'bool' = False) -> 'EditResult'`
Edit a file by replacing string occurrences. Returns EditResult.
*类型提示*: {'file_path': "<class 'str'>", 'old_string': "<class 'str'>", 'new_string': "<class 'str'>", 'replace_all': "<class 'bool'>", 'return': "<class 'deepagents.backends.protocol.EditResult'>"}
##### `execute(self, command: 'str') -> 'ExecuteResponse'`
  Execute a command in the sandbox and return ExecuteResponse.
  
  Args:
      command: Full shell command string to execute.
  
  Returns:
      ExecuteResponse with combined output, exit code, optional signal, and truncation flag.
*类型提示*: {'command': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.ExecuteResponse'>"}
##### `glob_info(self, pattern: 'str', path: 'str' = '/') -> 'list[FileInfo]'`
Structured glob matching returning FileInfo dicts.
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `grep_raw(self, pattern: 'str', path: 'str | None' = None, glob: 'str | None' = None) -> 'list[GrepMatch] | str'`
Structured search results or error string for invalid input.
*类型提示*: {'pattern': "<class 'str'>", 'path': 'str | None', 'glob': 'str | None', 'return': 'list[deepagents.backends.protocol.GrepMatch] | str'}
##### `ls_info(self, path: 'str') -> 'list[FileInfo]'`
Structured listing with file metadata using os.scandir.
*类型提示*: {'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `read(self, file_path: 'str', offset: 'int' = 0, limit: 'int' = 2000) -> 'str'`
Read file content with line numbers using a single shell command.
*类型提示*: {'file_path': "<class 'str'>", 'offset': "<class 'int'>", 'limit': "<class 'int'>", 'return': "<class 'str'>"}
##### `upload_files(self, files: 'list[tuple[str, bytes]]') -> 'list[FileUploadResponse]'`
  Upload multiple files to the sandbox.
  
  Implementations must support partial success - catch exceptions per-file
  and return errors in FileUploadResponse objects rather than raising.
*类型提示*: {'files': 'list[tuple[str, bytes]]', 'return': 'list[deepagents.backends.protocol.FileUploadResponse]'}
##### `write(self, file_path: 'str', content: 'str') -> 'WriteResult'`
Create a new file. Returns WriteResult; error populated on failure.
*类型提示*: {'file_path': "<class 'str'>", 'content': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.WriteResult'>"}

###### 模块: `deepagents.backends.state`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/state.py`

**描述**:
StateBackend: Store files in LangGraph agent state (ephemeral).


## 类
######## 类: `StateBackend`(BackendProtocol)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/state.py`

**描述**:
  Backend that stores files in agent state (ephemeral).
  
  Uses LangGraph's state management and checkpointing. Files persist within
  a conversation thread but not across threads. State is automatically
  checkpointed after each agent step.
  
  Special handling: Since LangGraph state must be updated via Command objects
  (not direct mutation), operations return Command objects instead of None.
  This is indicated by the uses_state=True flag.

**方法**:
##### `download_files(self, paths: list[str]) -> list[deepagents.backends.protocol.FileDownloadResponse]`
  Download multiple files from the sandbox.
  
  This API is designed to allow developers to use it either directly or
  by exposing it to LLMs via custom tools.
  
  Args:
      paths: List of file paths to download.
  
  Returns:
      List of FileDownloadResponse objects, one per input path.
      Response order matches input order (response[i] for paths[i]).
      Check the error field to determine success/failure per file.
*类型提示*: {'paths': 'list[str]', 'return': 'list[deepagents.backends.protocol.FileDownloadResponse]'}
##### `edit(self, file_path: str, old_string: str, new_string: str, replace_all: bool = False) -> deepagents.backends.protocol.EditResult`
  Edit a file by replacing string occurrences.
  Returns EditResult with files_update and occurrences.
*类型提示*: {'file_path': "<class 'str'>", 'old_string': "<class 'str'>", 'new_string': "<class 'str'>", 'replace_all': "<class 'bool'>", 'return': "<class 'deepagents.backends.protocol.EditResult'>"}
##### `glob_info(self, pattern: str, path: str = '/') -> list[deepagents.backends.protocol.FileInfo]`
Get FileInfo for files matching glob pattern.
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `grep_raw(self, pattern: str, path: str = '/', glob: str | None = None) -> list[deepagents.backends.protocol.GrepMatch] | str`
Structured search results or error string for invalid input.
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'glob': 'str | None', 'return': 'list[deepagents.backends.protocol.GrepMatch] | str'}
##### `ls_info(self, path: str) -> list[deepagents.backends.protocol.FileInfo]`
  List files and directories in the specified directory (non-recursive).
  
  Args:
      path: Absolute path to directory.
  
  Returns:
      List of FileInfo-like dicts for files and directories directly in the directory.
      Directories have a trailing / in their path and is_dir=True.
*类型提示*: {'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `read(self, file_path: str, offset: int = 0, limit: int = 2000) -> str`
  Read file content with line numbers.
  
  Args:
      file_path: Absolute file path
      offset: Line offset to start reading from (0-indexed)
      limit: Maximum number of lines to readReturns:
      Formatted file content with line numbers, or error message.
*类型提示*: {'file_path': "<class 'str'>", 'offset': "<class 'int'>", 'limit': "<class 'int'>", 'return': "<class 'str'>"}
##### `upload_files(self, files: list[tuple[str, bytes]]) -> list[deepagents.backends.protocol.FileUploadResponse]`
  Upload multiple files to the sandbox.
  
  This API is designed to allow developers to use it either directly or
  by exposing it to LLMs via custom tools.
  
  Args:
      files: List of (path, content) tuples to upload.
  
  Returns:
      List of FileUploadResponse objects, one per input file.
      Response order matches input order (response[i] for files[i]).
      Check the error field to determine success/failure per file.
  
  Examples:
      ```python
      responses = sandbox.upload_files(
          [
              ("/app/config.json", b"{...}"),
              ("/app/data.txt", b"content"),
          ]
      )
      ```
*类型提示*: {'files': 'list[tuple[str, bytes]]', 'return': 'list[deepagents.backends.protocol.FileUploadResponse]'}
##### `write(self, file_path: str, content: str) -> deepagents.backends.protocol.WriteResult`
  Create a new file with content.
  Returns WriteResult with files_update to update LangGraph state.
*类型提示*: {'file_path': "<class 'str'>", 'content': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.WriteResult'>"}

###### 模块: `deepagents.backends.store`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/store.py`

**描述**:
StoreBackend: Adapter for LangGraph's BaseStore (persistent, cross-thread).


## 类
######## 类: `StoreBackend`(BackendProtocol)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/store.py`

**描述**:
  Backend that stores files in LangGraph's BaseStore (persistent).
  
  Uses LangGraph's Store for persistent, cross-conversation storage.
  Files are organized via namespaces and persist across all threads.
  
  The namespace can include an optional assistant_id for multi-agent isolation.

**方法**:
##### `download_files(self, paths: list[str]) -> list[deepagents.backends.protocol.FileDownloadResponse]`
  Download multiple files from the store.
  
  Args:
      paths: List of file paths to download.
  
  Returns:
      List of FileDownloadResponse objects, one per input path.
      Response order matches input order.
*类型提示*: {'paths': 'list[str]', 'return': 'list[deepagents.backends.protocol.FileDownloadResponse]'}
##### `edit(self, file_path: str, old_string: str, new_string: str, replace_all: bool = False) -> deepagents.backends.protocol.EditResult`
  Edit a file by replacing string occurrences.
  Returns EditResult. External storage sets files_update=None.
*类型提示*: {'file_path': "<class 'str'>", 'old_string': "<class 'str'>", 'new_string': "<class 'str'>", 'replace_all': "<class 'bool'>", 'return': "<class 'deepagents.backends.protocol.EditResult'>"}
##### `glob_info(self, pattern: str, path: str = '/') -> list[deepagents.backends.protocol.FileInfo]`
Structured glob matching returning FileInfo dicts.
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `grep_raw(self, pattern: str, path: str = '/', glob: str | None = None) -> list[deepagents.backends.protocol.GrepMatch] | str`
Structured search results or error string for invalid input.
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'glob': 'str | None', 'return': 'list[deepagents.backends.protocol.GrepMatch] | str'}
##### `ls_info(self, path: str) -> list[deepagents.backends.protocol.FileInfo]`
  List files and directories in the specified directory (non-recursive).
  
  Args:
      path: Absolute path to directory.
  
  Returns:
      List of FileInfo-like dicts for files and directories directly in the directory.
      Directories have a trailing / in their path and is_dir=True.
*类型提示*: {'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `read(self, file_path: str, offset: int = 0, limit: int = 2000) -> str`
  Read file content with line numbers.
  
  Args:
      file_path: Absolute file path
      offset: Line offset to start reading from (0-indexed)limit: Maximum number of lines to read
  
  Returns:
      Formatted file content with line numbers, or error message.
*类型提示*: {'file_path': "<class 'str'>", 'offset': "<class 'int'>", 'limit': "<class 'int'>", 'return': "<class 'str'>"}
##### `upload_files(self, files: list[tuple[str, bytes]]) -> list[deepagents.backends.protocol.FileUploadResponse]`
  Upload multiple files to the store.
  
  Args:
      files: List of (path, content) tuples where content is bytes.
  
  Returns:
      List of FileUploadResponse objects, one per input file.
      Response order matches input order.
*类型提示*: {'files': 'list[tuple[str, bytes]]', 'return': 'list[deepagents.backends.protocol.FileUploadResponse]'}
##### `write(self, file_path: str, content: str) -> deepagents.backends.protocol.WriteResult`
  Create a new file with content.
  Returns WriteResult. External storage sets files_update=None.
*类型提示*: {'file_path': "<class 'str'>", 'content': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.WriteResult'>"}

###### 模块: `deepagents.backends.utils`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/utils.py`

**描述**:
  Shared utility functions for memory backend implementations.
  
  This module contains both user-facing string formatters and structured
  helpers used by backends and the composite router. Structured helpers
  enable composition without fragile string parsing.


## 函数
######## 函数: `build_grep_results_dict`
**签名**: `build_grep_results_dict(matches: list[deepagents.backends.protocol.GrepMatch]) -> dict[str, list[tuple[int, str]]]`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/utils.py`

**描述**:
Group structured matches into the legacy dict form used by formatters.

**类型提示**:
- `matches`: list[deepagents.backends.protocol.GrepMatch]
- `return`: dict[str, list[tuple[int, str]]]

######## 函数: `check_empty_content`
**签名**: `check_empty_content(content: str) -> str | None`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/utils.py`

**描述**:
  Check if content is empty and return warning message.
  
  Args:
      content: Content to check
  
  Returns:
      Warning message if empty, None otherwise

**类型提示**:
- `content`: <class 'str'>
- `return`: str | None

######## 函数: `create_file_data`
**签名**: `create_file_data(content: str, created_at: str | None = None) -> dict[str, typing.Any]`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/utils.py`

**描述**:
  Create a FileData object with timestamps.
  
  Args:
      content: File content as string
      created_at: Optional creation timestamp (ISO format)
  
  Returns:
      FileData dict with content and timestamps

**类型提示**:
- `content`: <class 'str'>
- `created_at`: str | None
- `return`: dict[str, typing.Any]

######## 函数: `file_data_to_string`
**签名**: `file_data_to_string(file_data: dict[str, typing.Any]) -> str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/utils.py`

**描述**:
  Convert FileData to plain string content.
  
  Args:
      file_data: FileData dict with 'content' key
  
  Returns:
      Content as string with lines joined by newlines

**类型提示**:
- `file_data`: dict[str, typing.Any]
- `return`: <class 'str'>

######## 函数: `format_content_with_line_numbers`
**签名**: `format_content_with_line_numbers(content: str | list[str], start_line: int = 1) -> str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/utils.py`

**描述**:
  Format file content with line numbers (cat -n style).
  
  Chunks lines longer than MAX_LINE_LENGTH with continuation markers (e.g., 5.1, 5.2).
  
  Args:
      content: File content as string or list of lines
      start_line: Starting line number (default: 1)
  
  Returns:
      Formatted content with line numbers and continuation markers

**类型提示**:
- `content`: str | list[str]
- `start_line`: <class 'int'>
- `return`: <class 'str'>

######## 函数: `format_grep_matches`
**签名**: `format_grep_matches(matches: list[deepagents.backends.protocol.GrepMatch], output_mode: Literal['files_with_matches', 'content', 'count']) -> str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/utils.py`

**描述**:
Format structured grep matches using existing formatting logic.

**类型提示**:
- `matches`: list[deepagents.backends.protocol.GrepMatch]
- `output_mode`: typing.Literal['files_with_matches', 'content', 'count']
- `return`: <class 'str'>

######## 函数: `format_read_response`
**签名**: `format_read_response(file_data: dict[str, typing.Any], offset: int, limit: int) -> str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/utils.py`

**描述**:
  Format file data for read response with line numbers.
  
  Args:
      file_data: FileData dict
      offset: Line offset (0-indexed)
      limit: Maximum number of lines
  
  Returns:
      Formatted content or error message

**类型提示**:
- `file_data`: dict[str, typing.Any]
- `offset`: <class 'int'>
- `limit`: <class 'int'>
- `return`: <class 'str'>

######## 函数: `grep_matches_from_files`
**签名**: `grep_matches_from_files(files: dict[str, typing.Any], pattern: str, path: str | None = None, glob: str | None = None) -> list[deepagents.backends.protocol.GrepMatch] | str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/utils.py`

**描述**:
  Return structured grep matches from an in-memory files mapping.
  
  Returns a list of GrepMatch on success, or a string for invalid inputs
  (e.g., invalid regex). We deliberately do not raise here to keep backends
  non-throwing in tool contexts and preserve user-facing error messages.

**类型提示**:
- `files`: dict[str, typing.Any]
- `pattern`: <class 'str'>
- `path`: str | None
- `glob`: str | None
- `return`: list[deepagents.backends.protocol.GrepMatch] | str

######## 函数: `perform_string_replacement`
**签名**: `perform_string_replacement(content: str, old_string: str, new_string: str, replace_all: bool) -> tuple[str, int] | str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/utils.py`

**描述**:
  Perform string replacement with occurrence validation.
  
  Args:
      content: Original content
      old_string: String to replace
      new_string: Replacement string
      replace_all: Whether to replace all occurrences
  
  Returns:
      Tuple of (new_content, occurrences) on success, or error message string

**类型提示**:
- `content`: <class 'str'>
- `old_string`: <class 'str'>
- `new_string`: <class 'str'>
- `replace_all`: <class 'bool'>
- `return`: tuple[str, int] | str

######## 函数: `sanitize_tool_call_id`
**签名**: `sanitize_tool_call_id(tool_call_id: str) -> str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/utils.py`

**描述**:
  Sanitize tool_call_id to prevent path traversal and separator issues.
  
  Replaces dangerous characters (., /, \) with underscores.

**类型提示**:
- `tool_call_id`: <class 'str'>
- `return`: <class 'str'>

######## 函数: `truncate_if_too_long`
**签名**: `truncate_if_too_long(result: list[str] | str) -> list[str] | str`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/utils.py`

**描述**:
Truncate list or string result if it exceeds token limit (rough estimate: 4 chars/token).

**类型提示**:
- `result`: list[str] | str
- `return`: list[str] | str

######## 函数: `update_file_data`
**签名**: `update_file_data(file_data: dict[str, typing.Any], content: str) -> dict[str, typing.Any]`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/utils.py`

**描述**:
  Update FileData with new content, preserving creation timestamp.
  
  Args:
      file_data: Existing FileData dict
      content: New content as string
  
  Returns:
      Updated FileData dict

**类型提示**:
- `file_data`: dict[str, typing.Any]
- `content`: <class 'str'>
- `return`: dict[str, typing.Any]


## 类
###### 类: `BackendProtocol`(Protocol)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/protocol.py`

**描述**:
  Protocol for pluggable memory backends (single, unified).
  
  Backends can store files in different locations (state, filesystem, database, etc.)
  and provide a uniform interface for file operations.
  
  All file data is represented as dicts with the following structure:
  {
      "content": list[str], # Lines of text content
      "created_at": str, # ISO format timestamp
      "modified_at": str, # ISO format timestamp
  }

**方法**:
##### `download_files(self, paths: list[str]) -> list[deepagents.backends.protocol.FileDownloadResponse]`
  Download multiple files from the sandbox.
  
  This API is designed to allow developers to use it either directly or
  by exposing it to LLMs via custom tools.
  
  Args:
      paths: List of file paths to download.
  
  Returns:
      List of FileDownloadResponse objects, one per input path.
      Response order matches input order (response[i] for paths[i]).
      Check the error field to determine success/failure per file.
*类型提示*: {'paths': 'list[str]', 'return': 'list[deepagents.backends.protocol.FileDownloadResponse]'}
##### `edit(self, file_path: str, old_string: str, new_string: str, replace_all: bool = False) -> deepagents.backends.protocol.EditResult`
Edit a file by replacing string occurrences. Returns EditResult.
*类型提示*: {'file_path': "<class 'str'>", 'old_string': "<class 'str'>", 'new_string': "<class 'str'>", 'replace_all': "<class 'bool'>", 'return': "<class 'deepagents.backends.protocol.EditResult'>"}
##### `glob_info(self, pattern: str, path: str = '/') -> list['FileInfo']`
Structured glob matching returning FileInfo dicts.
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `grep_raw(self, pattern: str, path: str | None = None, glob: str | None = None) -> list['GrepMatch'] | str`
Structured search results or error string for invalid input.
*类型提示*: {'pattern': "<class 'str'>", 'path': 'str | None', 'glob': 'str | None', 'return': 'list[deepagents.backends.protocol.GrepMatch] | str'}
##### `ls_info(self, path: str) -> list['FileInfo']`
Structured listing with file metadata.
*类型提示*: {'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `read(self, file_path: str, offset: int = 0, limit: int = 2000) -> str`
Read file content with line numbers or an error string.
*类型提示*: {'file_path': "<class 'str'>", 'offset': "<class 'int'>", 'limit': "<class 'int'>", 'return': "<class 'str'>"}
##### `upload_files(self, files: list[tuple[str, bytes]]) -> list[deepagents.backends.protocol.FileUploadResponse]`
  Upload multiple files to the sandbox.
  
  This API is designed to allow developers to use it either directly or
  by exposing it to LLMs via custom tools.
  
  Args:
      files: List of (path, content) tuples to upload.
  
  Returns:
      List of FileUploadResponse objects, one per input file.
      Response order matches input order (response[i] for files[i]).
      Check the error field to determine success/failure per file.
  
  Examples:
      ```python
      responses = sandbox.upload_files(
          [
              ("/app/config.json", b"{...}"),
              ("/app/data.txt", b"content"),
          ]
      )
      ```
*类型提示*: {'files': 'list[tuple[str, bytes]]', 'return': 'list[deepagents.backends.protocol.FileUploadResponse]'}
##### `write(self, file_path: str, content: str) -> deepagents.backends.protocol.WriteResult`
Create a new file. Returns WriteResult; error populated on failure.
*类型提示*: {'file_path': "<class 'str'>", 'content': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.WriteResult'>"}

###### 类: `CompositeBackend`(object)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/composite.py`

**方法**:
##### `download_files(self, paths: list[str]) -> list[deepagents.backends.protocol.FileDownloadResponse]`
  Download multiple files, batching by backend for efficiency.
  
  Groups paths by their target backend, calls each backend's download_files
  once with all paths for that backend, then merges results in original order.
  
  Args:
      paths: List of file paths to download.
  
  Returns:
      List of FileDownloadResponse objects, one per input path.
      Response order matches input order.
*类型提示*: {'paths': 'list[str]', 'return': 'list[deepagents.backends.protocol.FileDownloadResponse]'}
##### `edit(self, file_path: str, old_string: str, new_string: str, replace_all: bool = False) -> deepagents.backends.protocol.EditResult`
  Edit a file, routing to appropriate backend.
  
  Args:
      file_path: Absolute file path
      old_string: String to find and replace
      new_string: Replacement string
      replace_all: If True, replace all occurrencesReturns:
      Success message or Command object, or error message on failure.
*类型提示*: {'file_path': "<class 'str'>", 'old_string': "<class 'str'>", 'new_string': "<class 'str'>", 'replace_all': "<class 'bool'>", 'return': "<class 'deepagents.backends.protocol.EditResult'>"}
##### `execute(self, command: str) -> deepagents.backends.protocol.ExecuteResponse`
  Execute a command via the default backend.
  
  Execution is not path-specific, so it always delegates to the default backend.
  The default backend must implement SandboxBackendProtocol for this to work.
  
  Args:
      command: Full shell command string to execute.
  
  Returns:
      ExecuteResponse with combined output, exit code, and truncation flag.
  
  Raises:
      NotImplementedError: If default backend doesn't support execution.
*类型提示*: {'command': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.ExecuteResponse'>"}
##### `glob_info(self, pattern: str, path: str = '/') -> list[deepagents.backends.protocol.FileInfo]`
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `grep_raw(self, pattern: str, path: str | None = None, glob: str | None = None) -> list[deepagents.backends.protocol.GrepMatch] | str`
*类型提示*: {'pattern': "<class 'str'>", 'path': 'str | None', 'glob': 'str | None', 'return': 'list[deepagents.backends.protocol.GrepMatch] | str'}
##### `ls_info(self, path: str) -> list[deepagents.backends.protocol.FileInfo]`
  List files and directories in the specified directory (non-recursive).
  
  Args:
      path: Absolute path to directory.
  
  Returns:
      List of FileInfo-like dicts with route prefixes added, for files and directories directly in the directory.
      Directories have a trailing / in their path and is_dir=True.
*类型提示*: {'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `read(self, file_path: str, offset: int = 0, limit: int = 2000) -> str`
  Read file content, routing to appropriate backend.
  
  Args:
      file_path: Absolute file path
      offset: Line offset to start reading from (0-indexed)
      limit: Maximum number of lines to readReturns:
      Formatted file content with line numbers, or error message.
*类型提示*: {'file_path': "<class 'str'>", 'offset': "<class 'int'>", 'limit': "<class 'int'>", 'return': "<class 'str'>"}
##### `upload_files(self, files: list[tuple[str, bytes]]) -> list[deepagents.backends.protocol.FileUploadResponse]`
  Upload multiple files, batching by backend for efficiency.
  
  Groups files by their target backend, calls each backend's upload_files
  once with all files for that backend, then merges results in original order.
  
  Args:
      files: List of (path, content) tuples to upload.
  
  Returns:
      List of FileUploadResponse objects, one per input file.
      Response order matches input order.
*类型提示*: {'files': 'list[tuple[str, bytes]]', 'return': 'list[deepagents.backends.protocol.FileUploadResponse]'}
##### `write(self, file_path: str, content: str) -> deepagents.backends.protocol.WriteResult`
  Create a new file, routing to appropriate backend.
  
  Args:
      file_path: Absolute file path
      content: File content as a stringReturns:
      Success message or Command object, or error if file already exists.
*类型提示*: {'file_path': "<class 'str'>", 'content': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.WriteResult'>"}

###### 类: `FilesystemBackend`(BackendProtocol)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/filesystem.py`

**描述**:
  Backend that reads and writes files directly from the filesystem.
  
  Files are accessed using their actual filesystem paths. Relative paths are
  resolved relative to the current working directory. Content is read/written
  as plain text, and metadata (timestamps) are derived from filesystem stats.

**方法**:
##### `download_files(self, paths: list[str]) -> list[deepagents.backends.protocol.FileDownloadResponse]`
  Download multiple files from the filesystem.
  
  Args:
      paths: List of file paths to download.
  
  Returns:
      List of FileDownloadResponse objects, one per input path.
*类型提示*: {'paths': 'list[str]', 'return': 'list[deepagents.backends.protocol.FileDownloadResponse]'}
##### `edit(self, file_path: str, old_string: str, new_string: str, replace_all: bool = False) -> deepagents.backends.protocol.EditResult`
  Edit a file by replacing string occurrences.
  Returns EditResult. External storage sets files_update=None.
*类型提示*: {'file_path': "<class 'str'>", 'old_string': "<class 'str'>", 'new_string': "<class 'str'>", 'replace_all': "<class 'bool'>", 'return': "<class 'deepagents.backends.protocol.EditResult'>"}
##### `glob_info(self, pattern: str, path: str = '/') -> list[deepagents.backends.protocol.FileInfo]`
Structured glob matching returning FileInfo dicts.
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `grep_raw(self, pattern: str, path: str | None = None, glob: str | None = None) -> list[deepagents.backends.protocol.GrepMatch] | str`
Structured search results or error string for invalid input.
*类型提示*: {'pattern': "<class 'str'>", 'path': 'str | None', 'glob': 'str | None', 'return': 'list[deepagents.backends.protocol.GrepMatch] | str'}
##### `ls_info(self, path: str) -> list[deepagents.backends.protocol.FileInfo]`
  List files and directories in the specified directory (non-recursive).
  
  Args:
      path: Absolute directory path to list files from.
  
  Returns:
      List of FileInfo-like dicts for files and directories directly in the directory.
      Directories have a trailing / in their path and is_dir=True.
*类型提示*: {'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `read(self, file_path: str, offset: int = 0, limit: int = 2000) -> str`
  Read file content with line numbers.
  
  Args:
      file_path: Absolute or relative file path
      offset: Line offset to start reading from (0-indexed)
      limit: Maximum number of lines to readReturns:
      Formatted file content with line numbers, or error message.
*类型提示*: {'file_path': "<class 'str'>", 'offset': "<class 'int'>", 'limit': "<class 'int'>", 'return': "<class 'str'>"}
##### `upload_files(self, files: list[tuple[str, bytes]]) -> list[deepagents.backends.protocol.FileUploadResponse]`
  Upload multiple files to the filesystem.
  
  Args:
      files: List of (path, content) tuples where content is bytes.
  
  Returns:
      List of FileUploadResponse objects, one per input file.
      Response order matches input order.
*类型提示*: {'files': 'list[tuple[str, bytes]]', 'return': 'list[deepagents.backends.protocol.FileUploadResponse]'}
##### `write(self, file_path: str, content: str) -> deepagents.backends.protocol.WriteResult`
  Create a new file with content.
  Returns WriteResult. External storage sets files_update=None.
*类型提示*: {'file_path': "<class 'str'>", 'content': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.WriteResult'>"}

###### 类: `StateBackend`(BackendProtocol)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/state.py`

**描述**:
  Backend that stores files in agent state (ephemeral).
  
  Uses LangGraph's state management and checkpointing. Files persist within
  a conversation thread but not across threads. State is automatically
  checkpointed after each agent step.
  
  Special handling: Since LangGraph state must be updated via Command objects
  (not direct mutation), operations return Command objects instead of None.
  This is indicated by the uses_state=True flag.

**方法**:
##### `download_files(self, paths: list[str]) -> list[deepagents.backends.protocol.FileDownloadResponse]`
  Download multiple files from the sandbox.
  
  This API is designed to allow developers to use it either directly or
  by exposing it to LLMs via custom tools.
  
  Args:
      paths: List of file paths to download.
  
  Returns:
      List of FileDownloadResponse objects, one per input path.
      Response order matches input order (response[i] for paths[i]).
      Check the error field to determine success/failure per file.
*类型提示*: {'paths': 'list[str]', 'return': 'list[deepagents.backends.protocol.FileDownloadResponse]'}
##### `edit(self, file_path: str, old_string: str, new_string: str, replace_all: bool = False) -> deepagents.backends.protocol.EditResult`
  Edit a file by replacing string occurrences.
  Returns EditResult with files_update and occurrences.
*类型提示*: {'file_path': "<class 'str'>", 'old_string': "<class 'str'>", 'new_string': "<class 'str'>", 'replace_all': "<class 'bool'>", 'return': "<class 'deepagents.backends.protocol.EditResult'>"}
##### `glob_info(self, pattern: str, path: str = '/') -> list[deepagents.backends.protocol.FileInfo]`
Get FileInfo for files matching glob pattern.
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `grep_raw(self, pattern: str, path: str = '/', glob: str | None = None) -> list[deepagents.backends.protocol.GrepMatch] | str`
Structured search results or error string for invalid input.
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'glob': 'str | None', 'return': 'list[deepagents.backends.protocol.GrepMatch] | str'}
##### `ls_info(self, path: str) -> list[deepagents.backends.protocol.FileInfo]`
  List files and directories in the specified directory (non-recursive).
  
  Args:
      path: Absolute path to directory.
  
  Returns:
      List of FileInfo-like dicts for files and directories directly in the directory.
      Directories have a trailing / in their path and is_dir=True.
*类型提示*: {'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `read(self, file_path: str, offset: int = 0, limit: int = 2000) -> str`
  Read file content with line numbers.
  
  Args:
      file_path: Absolute file path
      offset: Line offset to start reading from (0-indexed)
      limit: Maximum number of lines to readReturns:
      Formatted file content with line numbers, or error message.
*类型提示*: {'file_path': "<class 'str'>", 'offset': "<class 'int'>", 'limit': "<class 'int'>", 'return': "<class 'str'>"}
##### `upload_files(self, files: list[tuple[str, bytes]]) -> list[deepagents.backends.protocol.FileUploadResponse]`
  Upload multiple files to the sandbox.
  
  This API is designed to allow developers to use it either directly or
  by exposing it to LLMs via custom tools.
  
  Args:
      files: List of (path, content) tuples to upload.
  
  Returns:
      List of FileUploadResponse objects, one per input file.
      Response order matches input order (response[i] for files[i]).
      Check the error field to determine success/failure per file.
  
  Examples:
      ```python
      responses = sandbox.upload_files(
          [
              ("/app/config.json", b"{...}"),
              ("/app/data.txt", b"content"),
          ]
      )
      ```
*类型提示*: {'files': 'list[tuple[str, bytes]]', 'return': 'list[deepagents.backends.protocol.FileUploadResponse]'}
##### `write(self, file_path: str, content: str) -> deepagents.backends.protocol.WriteResult`
  Create a new file with content.
  Returns WriteResult with files_update to update LangGraph state.
*类型提示*: {'file_path': "<class 'str'>", 'content': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.WriteResult'>"}

###### 类: `StoreBackend`(BackendProtocol)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/backends/store.py`

**描述**:
  Backend that stores files in LangGraph's BaseStore (persistent).
  
  Uses LangGraph's Store for persistent, cross-conversation storage.
  Files are organized via namespaces and persist across all threads.
  
  The namespace can include an optional assistant_id for multi-agent isolation.

**方法**:
##### `download_files(self, paths: list[str]) -> list[deepagents.backends.protocol.FileDownloadResponse]`
  Download multiple files from the store.
  
  Args:
      paths: List of file paths to download.
  
  Returns:
      List of FileDownloadResponse objects, one per input path.
      Response order matches input order.
*类型提示*: {'paths': 'list[str]', 'return': 'list[deepagents.backends.protocol.FileDownloadResponse]'}
##### `edit(self, file_path: str, old_string: str, new_string: str, replace_all: bool = False) -> deepagents.backends.protocol.EditResult`
  Edit a file by replacing string occurrences.
  Returns EditResult. External storage sets files_update=None.
*类型提示*: {'file_path': "<class 'str'>", 'old_string': "<class 'str'>", 'new_string': "<class 'str'>", 'replace_all': "<class 'bool'>", 'return': "<class 'deepagents.backends.protocol.EditResult'>"}
##### `glob_info(self, pattern: str, path: str = '/') -> list[deepagents.backends.protocol.FileInfo]`
Structured glob matching returning FileInfo dicts.
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `grep_raw(self, pattern: str, path: str = '/', glob: str | None = None) -> list[deepagents.backends.protocol.GrepMatch] | str`
Structured search results or error string for invalid input.
*类型提示*: {'pattern': "<class 'str'>", 'path': "<class 'str'>", 'glob': 'str | None', 'return': 'list[deepagents.backends.protocol.GrepMatch] | str'}
##### `ls_info(self, path: str) -> list[deepagents.backends.protocol.FileInfo]`
  List files and directories in the specified directory (non-recursive).
  
  Args:
      path: Absolute path to directory.
  
  Returns:
      List of FileInfo-like dicts for files and directories directly in the directory.
      Directories have a trailing / in their path and is_dir=True.
*类型提示*: {'path': "<class 'str'>", 'return': 'list[deepagents.backends.protocol.FileInfo]'}
##### `read(self, file_path: str, offset: int = 0, limit: int = 2000) -> str`
  Read file content with line numbers.
  
  Args:
      file_path: Absolute file path
      offset: Line offset to start reading from (0-indexed)limit: Maximum number of lines to read
  
  Returns:
      Formatted file content with line numbers, or error message.
*类型提示*: {'file_path': "<class 'str'>", 'offset': "<class 'int'>", 'limit': "<class 'int'>", 'return': "<class 'str'>"}
##### `upload_files(self, files: list[tuple[str, bytes]]) -> list[deepagents.backends.protocol.FileUploadResponse]`
  Upload multiple files to the store.
  
  Args:
      files: List of (path, content) tuples where content is bytes.
  
  Returns:
      List of FileUploadResponse objects, one per input file.
      Response order matches input order.
*类型提示*: {'files': 'list[tuple[str, bytes]]', 'return': 'list[deepagents.backends.protocol.FileUploadResponse]'}
##### `write(self, file_path: str, content: str) -> deepagents.backends.protocol.WriteResult`
  Create a new file with content.
  Returns WriteResult. External storage sets files_update=None.
*类型提示*: {'file_path': "<class 'str'>", 'content': "<class 'str'>", 'return': "<class 'deepagents.backends.protocol.WriteResult'>"}

#### 模块: `deepagents.graph`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/graph.py`

**描述**:
Deepagents come with planning, filesystem, and subagents.


## 函数
###### 函数: `create_deep_agent`
**签名**: `create_deep_agent(model: str | langchain_core.language_models.chat_models.BaseChatModel | None = None, tools: collections.abc.Sequence[langchain_core.tools.base.BaseTool | collections.abc.Callable | dict[str, typing.Any]] | None = None, *, system_prompt: str | None = None, middleware: collections.abc.Sequence[langchain.agents.middleware.types.AgentMiddleware] = (), subagents: list[deepagents.middleware.subagents.SubAgent | deepagents.middleware.subagents.CompiledSubAgent] | None = None, response_format: Union[langchain.agents.structured_output.ToolStrategy[~SchemaT], langchain.agents.structured_output.ProviderStrategy[~SchemaT], langchain.agents.structured_output.AutoStrategy[~SchemaT], NoneType] = None, context_schema: type[typing.Any] | None = None, checkpointer: None | bool | langgraph.checkpoint.base.BaseCheckpointSaver = None, store: langgraph.store.base.BaseStore | None = None, backend: deepagents.backends.protocol.BackendProtocol | collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolRuntime], deepagents.backends.protocol.BackendProtocol] | None = None, interrupt_on: dict[str, bool | langchain.agents.middleware.human_in_the_loop.InterruptOnConfig] | None = None, debug: bool = False, name: str | None = None, cache: langgraph.cache.base.BaseCache | None = None) -> langgraph.graph.state.CompiledStateGraph`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/graph.py`

**描述**:
  Create a deep agent.
  
  This agent will by default have access to a tool to write todos (write_todos),
  seven file and execution tools: ls, read_file, write_file, edit_file, glob, grep, execute,
  and a tool to call subagents.
  
  The execute tool allows running shell commands if the backend implements SandboxBackendProtocol.
  For non-sandbox backends, the execute tool will return an error message.
  
  Args:
      model: The model to use. Defaults to Claude Sonnet 4.
      tools: The tools the agent should have access to.
      system_prompt: The additional instructions the agent should have. Will go in
          the system prompt.
      middleware: Additional middleware to apply after standard middleware.
      subagents: The subagents to use. Each subagent should be a dictionary with the
          following keys:
              - `name`
              - `description` (used by the main agent to decide whether to call the
                sub agent)
              - `prompt` (used as the system prompt in the subagent)
              - (optional) `tools`
              - (optional) `model` (either a LanguageModelLike instance or dict
                settings)
              - (optional) `middleware` (list of AgentMiddleware)
      response_format: A structured output response format to use for the agent.
      context_schema: The schema of the deep agent.
      checkpointer: Optional checkpointer for persisting agent state between runs.
      store: Optional store for persistent storage (required if backend uses StoreBackend).
      backend: Optional backend for file storage and execution. Pass either a Backend instance
          or a callable factory like `lambda rt: StateBackend(rt)`. For execution support,
          use a backend that implements SandboxBackendProtocol.
      interrupt_on: Optional Dict[str, bool | InterruptOnConfig] mapping tool names to
          interrupt configs.
      debug: Whether to enable debug mode. Passed through to create_agent.
      name: The name of the agent. Passed through to create_agent.
      cache: The cache to use for the agent. Passed through to create_agent.
  
  Returns:
      A configured deep agent.

**类型提示**:
- `model`: str | langchain_core.language_models.chat_models.BaseChatModel | None
- `tools`: collections.abc.Sequence[langchain_core.tools.base.BaseTool | collections.abc.Callable | dict[str, typing.Any]] | None
- `system_prompt`: str | None
- `middleware`: collections.abc.Sequence[langchain.agents.middleware.types.AgentMiddleware]
- `subagents`: list[deepagents.middleware.subagents.SubAgent | deepagents.middleware.subagents.CompiledSubAgent] | None
- `response_format`: typing.Union[langchain.agents.structured_output.ToolStrategy[~SchemaT], langchain.agents.structured_output.ProviderStrategy[~SchemaT], langchain.agents.structured_output.AutoStrategy[~SchemaT], NoneType]
- `context_schema`: type[typing.Any] | None
- `checkpointer`: None | bool | langgraph.checkpoint.base.BaseCheckpointSaver
- `store`: langgraph.store.base.BaseStore | None
- `backend`: deepagents.backends.protocol.BackendProtocol | collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolRuntime], deepagents.backends.protocol.BackendProtocol] | None
- `interrupt_on`: dict[str, bool | langchain.agents.middleware.human_in_the_loop.InterruptOnConfig] | None
- `debug`: <class 'bool'>
- `name`: str | None
- `cache`: langgraph.cache.base.BaseCache | None
- `return`: <class 'langgraph.graph.state.CompiledStateGraph'>

###### 函数: `get_default_model`
**签名**: `get_default_model() -> langchain_anthropic.chat_models.ChatAnthropic`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/graph.py`

**描述**:
  Get the default model for deep agents.
  
  Returns:
      ChatAnthropic instance configured with Claude Sonnet 4.

**类型提示**:
- `return`: <class 'langchain_anthropic.chat_models.ChatAnthropic'>

#### 模块: `deepagents.middleware`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/__init__.py`

**描述**:
Middleware for the DeepAgent.


## 子模块
###### 模块: `deepagents.middleware.filesystem`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/filesystem.py`

**描述**:
Middleware for providing filesystem tools to an agent.


## 类
######## 类: `FileData`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/filesystem.py`

**描述**:
Data structure for storing file contents with metadata.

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

######## 类: `FilesystemMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/filesystem.py`

**描述**:
  Middleware for providing filesystem and optional execution tools to an agent.
  
  This middleware adds filesystem tools to the agent: ls, read_file, write_file,
  edit_file, glob, and grep. Files can be stored using any backend that implements
  the BackendProtocol.
  
  If the backend implements SandboxBackendProtocol, an execute tool is also added
  for running shell commands.
  
  Args:
      backend: Backend for file storage and optional execution. If not provided, defaults to StateBackend
          (ephemeral storage in agent state). For persistent storage or hybrid setups,
          use CompositeBackend with custom routes. For execution support, use a backend
          that implements SandboxBackendProtocol.
      system_prompt: Optional custom system prompt override.
      custom_tool_descriptions: Optional custom tool descriptions override.
      tool_token_limit_before_evict: Optional token limit before evicting a tool result to the filesystem.
  
  Example:
      ```python
      from deepagents.middleware.filesystem import FilesystemMiddleware
      from deepagents.backends import StateBackend, StoreBackend, CompositeBackend
      from langchain.agents import create_agent
  
      # Ephemeral storage only (default, no execution)
      agent = create_agent(middleware=[FilesystemMiddleware()])
  
      # With hybrid storage (ephemeral + persistent /memories/)
      backend = CompositeBackend(default=StateBackend(), routes={"/memories/": StoreBackend()})
      agent = create_agent(middleware=[FilesystemMiddleware(backend=backend)])
  
      # With sandbox backend (supports execution)
      from my_sandbox import DockerSandboxBackend
  
      sandbox = DockerSandboxBackend(container_id="my-container")
      agent = create_agent(middleware=[FilesystemMiddleware(backend=sandbox)])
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
##### `awrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]) -> langchain.agents.middleware.types.ModelResponse`
  (async) Update the system prompt and filter tools based on backend capabilities.
  
  Args:
      request: The model request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The model response from the handler.
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]', 'return': "<class 'langchain.agents.middleware.types.ModelResponse'>"}
##### `awrap_tool_call(self, request: langgraph.prebuilt.tool_node.ToolCallRequest, handler: collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolCallRequest], collections.abc.Awaitable[langchain_core.messages.tool.ToolMessage | langgraph.types.Command]]) -> langchain_core.messages.tool.ToolMessage | langgraph.types.Command`
  (async)Check the size of the tool call result and evict to filesystem if too large.
  
  Args:
      request: The tool call request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The raw ToolMessage, or a pseudo tool message with the ToolResult in state.
*类型提示*: {'request': "<class 'langgraph.prebuilt.tool_node.ToolCallRequest'>", 'handler': 'collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolCallRequest], collections.abc.Awaitable[langchain_core.messages.tool.ToolMessage | langgraph.types.Command]]', 'return': 'langchain_core.messages.tool.ToolMessage | langgraph.types.Command'}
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
##### `wrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]) -> langchain.agents.middleware.types.ModelResponse`
  Update the system prompt and filter tools based on backend capabilities.
  
  Args:
      request: The model request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The model response from the handler.
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]', 'return': "<class 'langchain.agents.middleware.types.ModelResponse'>"}
##### `wrap_tool_call(self, request: langgraph.prebuilt.tool_node.ToolCallRequest, handler: collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolCallRequest], langchain_core.messages.tool.ToolMessage | langgraph.types.Command]) -> langchain_core.messages.tool.ToolMessage | langgraph.types.Command`
  Check the size of the tool call result and evict to filesystem if too large.
  
  Args:
      request: The tool call request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The raw ToolMessage, or a pseudo tool message with the ToolResult in state.
*类型提示*: {'request': "<class 'langgraph.prebuilt.tool_node.ToolCallRequest'>", 'handler': 'collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolCallRequest], langchain_core.messages.tool.ToolMessage | langgraph.types.Command]', 'return': 'langchain_core.messages.tool.ToolMessage | langgraph.types.Command'}

######## 类: `FilesystemState`(Generic, dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/filesystem.py`

**描述**:
State for the filesystem middleware.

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

###### 模块: `deepagents.middleware.patch_tool_calls`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/patch_tool_calls.py`

**描述**:
Middleware to patch dangling tool calls in the messages history.


## 类
######## 类: `PatchToolCallsMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/patch_tool_calls.py`

**描述**:
Middleware to patch dangling tool calls in the messages history.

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
##### `before_agent(self, state: langchain.agents.middleware.types.AgentState, runtime: langgraph.runtime.Runtime[typing.Any]) -> dict[str, typing.Any] | None`
Before the agent runs, handle dangling tool calls from any AIMessage.
*类型提示*: {'state': "<class 'langchain.agents.middleware.types.AgentState'>", 'runtime': 'langgraph.runtime.Runtime[typing.Any]', 'return': 'dict[str, typing.Any] | None'}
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

###### 模块: `deepagents.middleware.subagents`
**文件路径**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/subagents.py`

**描述**:
Middleware for providing subagents to an agent via a `task` tool.


## 类
######## 类: `CompiledSubAgent`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/subagents.py`

**描述**:
A pre-compiled agent spec.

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

######## 类: `SubAgent`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/subagents.py`

**描述**:
  Specification for an agent.
  
  When specifying custom agents, the `default_middleware` from `SubAgentMiddleware`
  will be applied first, followed by any `middleware` specified in this spec.
  To use only custom middleware without the defaults, pass `default_middleware=[]`
  to `SubAgentMiddleware`.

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

######## 类: `SubAgentMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/subagents.py`

**描述**:
  Middleware for providing subagents to an agent via a `task` tool.
  
  This  middleware adds a `task` tool to the agent that can be used to invoke subagents.
  Subagents are useful for handling complex tasks that require multiple steps, or tasks
  that require a lot of context to resolve.
  
  A chief benefit of subagents is that they can handle multi-step tasks, and then return
  a clean, concise response to the main agent.
  
  Subagents are also great for different domains of expertise that require a narrower
  subset of tools and focus.
  
  This middleware comes with a default general-purpose subagent that can be used to
  handle the same tasks as the main agent, but with isolated context.
  
  Args:
      default_model: The model to use for subagents.
          Can be a LanguageModelLike or a dict for init_chat_model.
      default_tools: The tools to use for the default general-purpose subagent.
      default_middleware: Default middleware to apply to all subagents. If `None` (default),
          no default middleware is applied. Pass a list to specify custom middleware.
      default_interrupt_on: The tool configs to use for the default general-purpose subagent. These
          are also the fallback for any subagents that don't specify their own tool configs.
      subagents: A list of additional subagents to provide to the agent.
      system_prompt: Full system prompt override. When provided, completely replaces
          the agent's system prompt.
      general_purpose_agent: Whether to include the general-purpose agent. Defaults to `True`.
      task_description: Custom description for the task tool. If `None`, uses the
          default description template.
  
  Example:
      ```python
      from langchain.agents.middleware.subagents import SubAgentMiddleware
      from langchain.agents import create_agent
  
      # Basic usage with defaults (no default middleware)
      agent = create_agent(
          "openai:gpt-4o",
          middleware=[
              SubAgentMiddleware(
                  default_model="openai:gpt-4o",
                  subagents=[],
              )
          ],
      )
  
      # Add custom middleware to subagents
      agent = create_agent(
          "openai:gpt-4o",
          middleware=[
              SubAgentMiddleware(
                  default_model="openai:gpt-4o",
                  default_middleware=[TodoListMiddleware()],
                  subagents=[],
              )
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
##### `awrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]) -> langchain.agents.middleware.types.ModelResponse`
(async) Update the system prompt to include instructions on using subagents.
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
##### `wrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]) -> langchain.agents.middleware.types.ModelResponse`
Update the system prompt to include instructions on using subagents.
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


## 类
###### 类: `CompiledSubAgent`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/subagents.py`

**描述**:
A pre-compiled agent spec.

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

###### 类: `FilesystemMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/filesystem.py`

**描述**:
  Middleware for providing filesystem and optional execution tools to an agent.
  
  This middleware adds filesystem tools to the agent: ls, read_file, write_file,
  edit_file, glob, and grep. Files can be stored using any backend that implements
  the BackendProtocol.
  
  If the backend implements SandboxBackendProtocol, an execute tool is also added
  for running shell commands.
  
  Args:
      backend: Backend for file storage and optional execution. If not provided, defaults to StateBackend
          (ephemeral storage in agent state). For persistent storage or hybrid setups,
          use CompositeBackend with custom routes. For execution support, use a backend
          that implements SandboxBackendProtocol.
      system_prompt: Optional custom system prompt override.
      custom_tool_descriptions: Optional custom tool descriptions override.
      tool_token_limit_before_evict: Optional token limit before evicting a tool result to the filesystem.
  
  Example:
      ```python
      from deepagents.middleware.filesystem import FilesystemMiddleware
      from deepagents.backends import StateBackend, StoreBackend, CompositeBackend
      from langchain.agents import create_agent
  
      # Ephemeral storage only (default, no execution)
      agent = create_agent(middleware=[FilesystemMiddleware()])
  
      # With hybrid storage (ephemeral + persistent /memories/)
      backend = CompositeBackend(default=StateBackend(), routes={"/memories/": StoreBackend()})
      agent = create_agent(middleware=[FilesystemMiddleware(backend=backend)])
  
      # With sandbox backend (supports execution)
      from my_sandbox import DockerSandboxBackend
  
      sandbox = DockerSandboxBackend(container_id="my-container")
      agent = create_agent(middleware=[FilesystemMiddleware(backend=sandbox)])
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
##### `awrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]) -> langchain.agents.middleware.types.ModelResponse`
  (async) Update the system prompt and filter tools based on backend capabilities.
  
  Args:
      request: The model request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The model response from the handler.
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]', 'return': "<class 'langchain.agents.middleware.types.ModelResponse'>"}
##### `awrap_tool_call(self, request: langgraph.prebuilt.tool_node.ToolCallRequest, handler: collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolCallRequest], collections.abc.Awaitable[langchain_core.messages.tool.ToolMessage | langgraph.types.Command]]) -> langchain_core.messages.tool.ToolMessage | langgraph.types.Command`
  (async)Check the size of the tool call result and evict to filesystem if too large.
  
  Args:
      request: The tool call request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The raw ToolMessage, or a pseudo tool message with the ToolResult in state.
*类型提示*: {'request': "<class 'langgraph.prebuilt.tool_node.ToolCallRequest'>", 'handler': 'collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolCallRequest], collections.abc.Awaitable[langchain_core.messages.tool.ToolMessage | langgraph.types.Command]]', 'return': 'langchain_core.messages.tool.ToolMessage | langgraph.types.Command'}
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
##### `wrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]) -> langchain.agents.middleware.types.ModelResponse`
  Update the system prompt and filter tools based on backend capabilities.
  
  Args:
      request: The model request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The model response from the handler.
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]', 'return': "<class 'langchain.agents.middleware.types.ModelResponse'>"}
##### `wrap_tool_call(self, request: langgraph.prebuilt.tool_node.ToolCallRequest, handler: collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolCallRequest], langchain_core.messages.tool.ToolMessage | langgraph.types.Command]) -> langchain_core.messages.tool.ToolMessage | langgraph.types.Command`
  Check the size of the tool call result and evict to filesystem if too large.
  
  Args:
      request: The tool call request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The raw ToolMessage, or a pseudo tool message with the ToolResult in state.
*类型提示*: {'request': "<class 'langgraph.prebuilt.tool_node.ToolCallRequest'>", 'handler': 'collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolCallRequest], langchain_core.messages.tool.ToolMessage | langgraph.types.Command]', 'return': 'langchain_core.messages.tool.ToolMessage | langgraph.types.Command'}

###### 类: `SubAgent`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/subagents.py`

**描述**:
  Specification for an agent.
  
  When specifying custom agents, the `default_middleware` from `SubAgentMiddleware`
  will be applied first, followed by any `middleware` specified in this spec.
  To use only custom middleware without the defaults, pass `default_middleware=[]`
  to `SubAgentMiddleware`.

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

###### 类: `SubAgentMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/subagents.py`

**描述**:
  Middleware for providing subagents to an agent via a `task` tool.
  
  This  middleware adds a `task` tool to the agent that can be used to invoke subagents.
  Subagents are useful for handling complex tasks that require multiple steps, or tasks
  that require a lot of context to resolve.
  
  A chief benefit of subagents is that they can handle multi-step tasks, and then return
  a clean, concise response to the main agent.
  
  Subagents are also great for different domains of expertise that require a narrower
  subset of tools and focus.
  
  This middleware comes with a default general-purpose subagent that can be used to
  handle the same tasks as the main agent, but with isolated context.
  
  Args:
      default_model: The model to use for subagents.
          Can be a LanguageModelLike or a dict for init_chat_model.
      default_tools: The tools to use for the default general-purpose subagent.
      default_middleware: Default middleware to apply to all subagents. If `None` (default),
          no default middleware is applied. Pass a list to specify custom middleware.
      default_interrupt_on: The tool configs to use for the default general-purpose subagent. These
          are also the fallback for any subagents that don't specify their own tool configs.
      subagents: A list of additional subagents to provide to the agent.
      system_prompt: Full system prompt override. When provided, completely replaces
          the agent's system prompt.
      general_purpose_agent: Whether to include the general-purpose agent. Defaults to `True`.
      task_description: Custom description for the task tool. If `None`, uses the
          default description template.
  
  Example:
      ```python
      from langchain.agents.middleware.subagents import SubAgentMiddleware
      from langchain.agents import create_agent
  
      # Basic usage with defaults (no default middleware)
      agent = create_agent(
          "openai:gpt-4o",
          middleware=[
              SubAgentMiddleware(
                  default_model="openai:gpt-4o",
                  subagents=[],
              )
          ],
      )
  
      # Add custom middleware to subagents
      agent = create_agent(
          "openai:gpt-4o",
          middleware=[
              SubAgentMiddleware(
                  default_model="openai:gpt-4o",
                  default_middleware=[TodoListMiddleware()],
                  subagents=[],
              )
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
##### `awrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]) -> langchain.agents.middleware.types.ModelResponse`
(async) Update the system prompt to include instructions on using subagents.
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
##### `wrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]) -> langchain.agents.middleware.types.ModelResponse`
Update the system prompt to include instructions on using subagents.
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


## 类
#### 类: `CompiledSubAgent`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/subagents.py`

**描述**:
A pre-compiled agent spec.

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

#### 类: `FilesystemMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/filesystem.py`

**描述**:
  Middleware for providing filesystem and optional execution tools to an agent.
  
  This middleware adds filesystem tools to the agent: ls, read_file, write_file,
  edit_file, glob, and grep. Files can be stored using any backend that implements
  the BackendProtocol.
  
  If the backend implements SandboxBackendProtocol, an execute tool is also added
  for running shell commands.
  
  Args:
      backend: Backend for file storage and optional execution. If not provided, defaults to StateBackend
          (ephemeral storage in agent state). For persistent storage or hybrid setups,
          use CompositeBackend with custom routes. For execution support, use a backend
          that implements SandboxBackendProtocol.
      system_prompt: Optional custom system prompt override.
      custom_tool_descriptions: Optional custom tool descriptions override.
      tool_token_limit_before_evict: Optional token limit before evicting a tool result to the filesystem.
  
  Example:
      ```python
      from deepagents.middleware.filesystem import FilesystemMiddleware
      from deepagents.backends import StateBackend, StoreBackend, CompositeBackend
      from langchain.agents import create_agent
  
      # Ephemeral storage only (default, no execution)
      agent = create_agent(middleware=[FilesystemMiddleware()])
  
      # With hybrid storage (ephemeral + persistent /memories/)
      backend = CompositeBackend(default=StateBackend(), routes={"/memories/": StoreBackend()})
      agent = create_agent(middleware=[FilesystemMiddleware(backend=backend)])
  
      # With sandbox backend (supports execution)
      from my_sandbox import DockerSandboxBackend
  
      sandbox = DockerSandboxBackend(container_id="my-container")
      agent = create_agent(middleware=[FilesystemMiddleware(backend=sandbox)])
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
##### `awrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]) -> langchain.agents.middleware.types.ModelResponse`
  (async) Update the system prompt and filter tools based on backend capabilities.
  
  Args:
      request: The model request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The model response from the handler.
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]', 'return': "<class 'langchain.agents.middleware.types.ModelResponse'>"}
##### `awrap_tool_call(self, request: langgraph.prebuilt.tool_node.ToolCallRequest, handler: collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolCallRequest], collections.abc.Awaitable[langchain_core.messages.tool.ToolMessage | langgraph.types.Command]]) -> langchain_core.messages.tool.ToolMessage | langgraph.types.Command`
  (async)Check the size of the tool call result and evict to filesystem if too large.
  
  Args:
      request: The tool call request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The raw ToolMessage, or a pseudo tool message with the ToolResult in state.
*类型提示*: {'request': "<class 'langgraph.prebuilt.tool_node.ToolCallRequest'>", 'handler': 'collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolCallRequest], collections.abc.Awaitable[langchain_core.messages.tool.ToolMessage | langgraph.types.Command]]', 'return': 'langchain_core.messages.tool.ToolMessage | langgraph.types.Command'}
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
##### `wrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]) -> langchain.agents.middleware.types.ModelResponse`
  Update the system prompt and filter tools based on backend capabilities.
  
  Args:
      request: The model request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The model response from the handler.
*类型提示*: {'request': "<class 'langchain.agents.middleware.types.ModelRequest'>", 'handler': 'collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]', 'return': "<class 'langchain.agents.middleware.types.ModelResponse'>"}
##### `wrap_tool_call(self, request: langgraph.prebuilt.tool_node.ToolCallRequest, handler: collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolCallRequest], langchain_core.messages.tool.ToolMessage | langgraph.types.Command]) -> langchain_core.messages.tool.ToolMessage | langgraph.types.Command`
  Check the size of the tool call result and evict to filesystem if too large.
  
  Args:
      request: The tool call request being processed.
      handler: The handler function to call with the modified request.
  
  Returns:
      The raw ToolMessage, or a pseudo tool message with the ToolResult in state.
*类型提示*: {'request': "<class 'langgraph.prebuilt.tool_node.ToolCallRequest'>", 'handler': 'collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolCallRequest], langchain_core.messages.tool.ToolMessage | langgraph.types.Command]', 'return': 'langchain_core.messages.tool.ToolMessage | langgraph.types.Command'}

#### 类: `SubAgent`(dict)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/subagents.py`

**描述**:
  Specification for an agent.
  
  When specifying custom agents, the `default_middleware` from `SubAgentMiddleware`
  will be applied first, followed by any `middleware` specified in this spec.
  To use only custom middleware without the defaults, pass `default_middleware=[]`
  to `SubAgentMiddleware`.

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

#### 类: `SubAgentMiddleware`(AgentMiddleware)
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/middleware/subagents.py`

**描述**:
  Middleware for providing subagents to an agent via a `task` tool.
  
  This  middleware adds a `task` tool to the agent that can be used to invoke subagents.
  Subagents are useful for handling complex tasks that require multiple steps, or tasks
  that require a lot of context to resolve.
  
  A chief benefit of subagents is that they can handle multi-step tasks, and then return
  a clean, concise response to the main agent.
  
  Subagents are also great for different domains of expertise that require a narrower
  subset of tools and focus.
  
  This middleware comes with a default general-purpose subagent that can be used to
  handle the same tasks as the main agent, but with isolated context.
  
  Args:
      default_model: The model to use for subagents.
          Can be a LanguageModelLike or a dict for init_chat_model.
      default_tools: The tools to use for the default general-purpose subagent.
      default_middleware: Default middleware to apply to all subagents. If `None` (default),
          no default middleware is applied. Pass a list to specify custom middleware.
      default_interrupt_on: The tool configs to use for the default general-purpose subagent. These
          are also the fallback for any subagents that don't specify their own tool configs.
      subagents: A list of additional subagents to provide to the agent.
      system_prompt: Full system prompt override. When provided, completely replaces
          the agent's system prompt.
      general_purpose_agent: Whether to include the general-purpose agent. Defaults to `True`.
      task_description: Custom description for the task tool. If `None`, uses the
          default description template.
  
  Example:
      ```python
      from langchain.agents.middleware.subagents import SubAgentMiddleware
      from langchain.agents import create_agent
  
      # Basic usage with defaults (no default middleware)
      agent = create_agent(
          "openai:gpt-4o",
          middleware=[
              SubAgentMiddleware(
                  default_model="openai:gpt-4o",
                  subagents=[],
              )
          ],
      )
  
      # Add custom middleware to subagents
      agent = create_agent(
          "openai:gpt-4o",
          middleware=[
              SubAgentMiddleware(
                  default_model="openai:gpt-4o",
                  default_middleware=[TodoListMiddleware()],
                  subagents=[],
              )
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
##### `awrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], collections.abc.Awaitable[langchain.agents.middleware.types.ModelResponse]]) -> langchain.agents.middleware.types.ModelResponse`
(async) Update the system prompt to include instructions on using subagents.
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
##### `wrap_model_call(self, request: langchain.agents.middleware.types.ModelRequest, handler: collections.abc.Callable[[langchain.agents.middleware.types.ModelRequest], langchain.agents.middleware.types.ModelResponse]) -> langchain.agents.middleware.types.ModelResponse`
Update the system prompt to include instructions on using subagents.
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
#### 函数: `create_deep_agent`
**签名**: `create_deep_agent(model: str | langchain_core.language_models.chat_models.BaseChatModel | None = None, tools: collections.abc.Sequence[langchain_core.tools.base.BaseTool | collections.abc.Callable | dict[str, typing.Any]] | None = None, *, system_prompt: str | None = None, middleware: collections.abc.Sequence[langchain.agents.middleware.types.AgentMiddleware] = (), subagents: list[deepagents.middleware.subagents.SubAgent | deepagents.middleware.subagents.CompiledSubAgent] | None = None, response_format: Union[langchain.agents.structured_output.ToolStrategy[~SchemaT], langchain.agents.structured_output.ProviderStrategy[~SchemaT], langchain.agents.structured_output.AutoStrategy[~SchemaT], NoneType] = None, context_schema: type[typing.Any] | None = None, checkpointer: None | bool | langgraph.checkpoint.base.BaseCheckpointSaver = None, store: langgraph.store.base.BaseStore | None = None, backend: deepagents.backends.protocol.BackendProtocol | collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolRuntime], deepagents.backends.protocol.BackendProtocol] | None = None, interrupt_on: dict[str, bool | langchain.agents.middleware.human_in_the_loop.InterruptOnConfig] | None = None, debug: bool = False, name: str | None = None, cache: langgraph.cache.base.BaseCache | None = None) -> langgraph.graph.state.CompiledStateGraph`
**源文件**: `/Users/robertsong/Downloads/code/IPLA-deepagents/.venv/lib/python3.12/site-packages/deepagents/graph.py`

**描述**:
  Create a deep agent.
  
  This agent will by default have access to a tool to write todos (write_todos),
  seven file and execution tools: ls, read_file, write_file, edit_file, glob, grep, execute,
  and a tool to call subagents.
  
  The execute tool allows running shell commands if the backend implements SandboxBackendProtocol.
  For non-sandbox backends, the execute tool will return an error message.
  
  Args:
      model: The model to use. Defaults to Claude Sonnet 4.
      tools: The tools the agent should have access to.
      system_prompt: The additional instructions the agent should have. Will go in
          the system prompt.
      middleware: Additional middleware to apply after standard middleware.
      subagents: The subagents to use. Each subagent should be a dictionary with the
          following keys:
              - `name`
              - `description` (used by the main agent to decide whether to call the
                sub agent)
              - `prompt` (used as the system prompt in the subagent)
              - (optional) `tools`
              - (optional) `model` (either a LanguageModelLike instance or dict
                settings)
              - (optional) `middleware` (list of AgentMiddleware)
      response_format: A structured output response format to use for the agent.
      context_schema: The schema of the deep agent.
      checkpointer: Optional checkpointer for persisting agent state between runs.
      store: Optional store for persistent storage (required if backend uses StoreBackend).
      backend: Optional backend for file storage and execution. Pass either a Backend instance
          or a callable factory like `lambda rt: StateBackend(rt)`. For execution support,
          use a backend that implements SandboxBackendProtocol.
      interrupt_on: Optional Dict[str, bool | InterruptOnConfig] mapping tool names to
          interrupt configs.
      debug: Whether to enable debug mode. Passed through to create_agent.
      name: The name of the agent. Passed through to create_agent.
      cache: The cache to use for the agent. Passed through to create_agent.
  
  Returns:
      A configured deep agent.

**类型提示**:
- `model`: str | langchain_core.language_models.chat_models.BaseChatModel | None
- `tools`: collections.abc.Sequence[langchain_core.tools.base.BaseTool | collections.abc.Callable | dict[str, typing.Any]] | None
- `system_prompt`: str | None
- `middleware`: collections.abc.Sequence[langchain.agents.middleware.types.AgentMiddleware]
- `subagents`: list[deepagents.middleware.subagents.SubAgent | deepagents.middleware.subagents.CompiledSubAgent] | None
- `response_format`: typing.Union[langchain.agents.structured_output.ToolStrategy[~SchemaT], langchain.agents.structured_output.ProviderStrategy[~SchemaT], langchain.agents.structured_output.AutoStrategy[~SchemaT], NoneType]
- `context_schema`: type[typing.Any] | None
- `checkpointer`: None | bool | langgraph.checkpoint.base.BaseCheckpointSaver
- `store`: langgraph.store.base.BaseStore | None
- `backend`: deepagents.backends.protocol.BackendProtocol | collections.abc.Callable[[langgraph.prebuilt.tool_node.ToolRuntime], deepagents.backends.protocol.BackendProtocol] | None
- `interrupt_on`: dict[str, bool | langchain.agents.middleware.human_in_the_loop.InterruptOnConfig] | None
- `debug`: <class 'bool'>
- `name`: str | None
- `cache`: langgraph.cache.base.BaseCache | None
- `return`: <class 'langgraph.graph.state.CompiledStateGraph'>

