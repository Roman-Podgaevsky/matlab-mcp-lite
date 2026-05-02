# Security Policy

This MCP server can execute arbitrary MATLAB code on the local machine.

Use only in trusted local environments.

## Risks

- Arbitrary MATLAB code execution
- File system access from MATLAB scripts
- Long-running or resource-heavy MATLAB processes
- Accidental modification or deletion of local files

## Recommendations

- Keep the server on stdio transport.
- Do not expose it over a network.
- Review tool calls before execution.
- Do not run untrusted `.m` files.
- Do not store secrets in MATLAB scripts or workspace variables.
- Prefer a disposable project directory for experiments.
