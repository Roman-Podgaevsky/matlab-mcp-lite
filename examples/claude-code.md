# Claude Code setup

Register the local MATLAB MCP server.

Linux/macOS:

```bash
claude mcp add --transport stdio matlab-lite -- python /absolute/path/to/matlab_mcp_server.py
```

Windows:

```powershell
claude mcp add --transport stdio matlab-lite -- C:\Users\<USER>\AppData\Local\Programs\Python\Python39\python.exe C:\path\to\matlab-mcp-lite\matlab_mcp_server.py
```

Test prompt:

```text
Use the MATLAB MCP server to calculate sin(pi/4) and return the result.
```

Another test:

```text
Use the MATLAB MCP server to list installed MATLAB toolboxes.
```
