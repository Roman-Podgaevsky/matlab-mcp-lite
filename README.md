# matlab-mcp-lite

Minimal dependency-free Python MCP server for local MATLAB automation through stdio JSON-RPC.

This project is intended for experiments, education, and lightweight local workflows where a small transparent Python implementation is preferable to a full-featured server.

## Status

Experimental side project.

The server is intentionally small and keeps the tool interface simple. The tool names and behavior are not intended to mirror the official MATLAB MCP Core Server.

## Relationship to MATLAB MCP Core Server

MathWorks provides the official MATLAB MCP Core Server.

This repository is an independent lightweight Python project inspired by the official MATLAB MCP Core Server, but it is not a fork and does not try to mirror the official tool interface.

This project is not affiliated with, endorsed by, or maintained by MathWorks.

For production workflows and full official MATLAB integration, prefer the MATLAB MCP Core Server from MathWorks.

## Features

- Execute MATLAB code through `matlab -batch`
- Run MATLAB `.m` files
- Dump small numeric variables from the MATLAB workspace as JSON
- Run MATLAB `checkcode` static analysis
- List installed MATLAB toolboxes and versions
- Pure Python
- No external Python dependencies
- stdio JSON-RPC transport

## Requirements

- Python 3.6+
- MATLAB available from the command line as `matlab`
- MCP-compatible client with stdio server support

Check MATLAB availability:

```bash
matlab -batch "disp('MATLAB is available')"
```

## Repository layout

```text
matlab-mcp-lite/
├─ README.md
├─ LICENSE
├─ NOTICE.md
├─ THIRD_PARTY_NOTICES.md
├─ SECURITY.md
├─ .gitignore
├─ matlab_mcp_server.py
└─ examples/
   ├─ claude-code.md
   └─ test_script.m
```

## Claude Code setup

Linux/macOS example:

```bash
claude mcp add --transport stdio matlab-lite -- python /absolute/path/to/matlab_mcp_server.py
```

Windows example:

```powershell
claude mcp add --transport stdio matlab-lite -- C:\Users\<USER>\AppData\Local\Programs\Python\Python39\python.exe C:\path\to\matlab-mcp-lite\matlab_mcp_server.py
```

## Available tools

### `matlab_execute`

Execute MATLAB code and return text output.

Input:

```json
{
  "code": "a = 2 + 2; disp(a)"
}
```

### `matlab_workspace`

Dump all numeric variables from the MATLAB workspace as JSON.

This is limited to numeric variables with fewer than 1000 elements.

### `matlab_run_file`

Run a MATLAB `.m` script file.

Input:

```json
{
  "script_path": "C:/path/to/script.m"
}
```

### `matlab_check_code`

Run MATLAB static analysis through `checkcode`.

Input:

```json
{
  "script_path": "C:/path/to/script.m"
}
```

### `matlab_detect_toolboxes`

List installed MATLAB toolboxes and versions.

## Limitations

- Each tool call starts MATLAB through `matlab -batch`.
- Workspace persistence between calls is not guaranteed.
- Large arrays are intentionally not dumped by `matlab_workspace`.
- Timeout is currently fixed in the Python script.
- The server assumes that the `matlab` command is available in `PATH`.
- This project has no official MathWorks support.
- This project does not provide MCP resources, extension-file support, or persistent MATLAB session management.

## Security warning

This server can execute arbitrary MATLAB code on the local machine.

Use only in trusted local environments. Review tool calls before execution.

## License

BSD-3-Clause. See `LICENSE`.

Third-party notices are listed in `THIRD_PARTY_NOTICES.md`.
