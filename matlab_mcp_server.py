# matlab_mcp_server.py
# MCP сервер без зависимостей — чистый JSON-RPC 2.0 через stdio
# Работает на Python 3.6+
# Регистрация:
#   claude mcp add --transport stdio matlab-local -- C:\Users\roma7\AppData\Local\Programs\Python\Python39\python.exe C:\Users\roma7\matlab-mcp-server\matlab_mcp_server.py

import sys
import json
import subprocess


# ── Инструменты ────────────────────────────────────────────────────────────────

TOOLS = [
    {
        "name": "matlab_execute",
        "description": "Execute MATLAB code and return output",
        "inputSchema": {
            "type": "object",
            "properties": {
                "code": {
                    "type": "string",
                    "description": "MATLAB code to execute"
                }
            },
            "required": ["code"]
        }
    },
    {
        "name": "matlab_workspace",
        "description": "Dump all numeric variables from MATLAB workspace as JSON",
        "inputSchema": {
            "type": "object",
            "properties": {}
        }
    },
    {
        "name": "matlab_run_file",
        "description": "Run a MATLAB .m script file",
        "inputSchema": {
            "type": "object",
            "properties": {
                "script_path": {
                    "type": "string",
                    "description": "Absolute path to .m file"
                }
            },
            "required": ["script_path"]
        }
    },
    {
        "name": "matlab_check_code",
        "description": "Static analysis of MATLAB code (style, errors, performance)",
        "inputSchema": {
            "type": "object",
            "properties": {
                "script_path": {
                    "type": "string",
                    "description": "Absolute path to .m file to analyze"
                }
            },
            "required": ["script_path"]
        }
    },
    {
        "name": "matlab_detect_toolboxes",
        "description": "List installed MATLAB toolboxes and their versions",
        "inputSchema": {
            "type": "object",
            "properties": {}
        }
    }
]


# ── MATLAB runner ───────────────────────────────────────────────────────────────

def run_matlab(code):
    result = subprocess.run(
        ["matlab", "-batch", code],
        capture_output=True,
        text=True,
        timeout=120
    )
    return result.stdout + result.stderr


def handle_tool(name, arguments):
    if name == "matlab_execute":
        return run_matlab(arguments["code"])

    if name == "matlab_workspace":
        dump_code = """
            s = struct();
            vars = who();
            for i = 1:numel(vars)
                val = evalin('base', vars{i});
                if isnumeric(val) && numel(val) < 1000
                    s.(vars{i}) = val;
                end
            end
            disp(jsonencode(s))
        """
        return run_matlab(dump_code)

    if name == "matlab_run_file":
        script_path = arguments["script_path"].replace("\\", "/")
        return run_matlab(f"run('{script_path}')")

    if name == "matlab_check_code":
        script_path = arguments["script_path"].replace("\\", "/")
        code = f"""
            issues = checkcode('{script_path}', '-struct');
            for i = 1:numel(issues)
                fprintf('Line %d: [%s] %s\\n', issues(i).line, issues(i).id, issues(i).message);
            end
            if isempty(issues)
                disp('No issues found.')
            end
        """
        return run_matlab(code)

    if name == "matlab_detect_toolboxes":
        code = """
            v = ver();
            for i = 1:numel(v)
                fprintf('%s | %s | %s\\n', v(i).Name, v(i).Version, v(i).Release);
            end
        """
        return run_matlab(code)

    return f"Unknown tool: {name}"


# ── JSON-RPC helpers ────────────────────────────────────────────────────────────

def send(obj):
    line = json.dumps(obj, ensure_ascii=False)
    sys.stdout.write(line + "\n")
    sys.stdout.flush()


def ok(req_id, result):
    send({"jsonrpc": "2.0", "id": req_id, "result": result})


def err(req_id, code, message):
    send({"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}})


# ── Обработчики методов ─────────────────────────────────────────────────────────

def handle(req):
    method = req.get("method")
    req_id = req.get("id")
    params = req.get("params", {})

    if req_id is None:
        return

    if method == "initialize":
        ok(req_id, {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "matlab-server", "version": "1.0.0"}
        })

    elif method == "tools/list":
        ok(req_id, {"tools": TOOLS})

    elif method == "tools/call":
        name = params.get("name")
        arguments = params.get("arguments", {})
        try:
            output = handle_tool(name, arguments)
            ok(req_id, {
                "content": [{"type": "text", "text": output}]
            })
        except Exception as e:
            err(req_id, -32000, str(e))

    else:
        err(req_id, -32601, f"Method not found: {method}")


# ── Main loop ───────────────────────────────────────────────────────────────────

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
            handle(req)
        except json.JSONDecodeError as e:
            err(None, -32700, f"Parse error: {e}")


if __name__ == "__main__":
    main()
