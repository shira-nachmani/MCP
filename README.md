\# PC Doctor MCP Server



An MCP (Model Context Protocol) server that lets an AI assistant diagnose

why a computer is slow. The AI calls the tools below, reads the results,

and explains what is slowing the machine down.



\## Tools



| Tool | Description |

|------|-------------|

| `get\_cpu\_memory` | Returns current CPU usage, core count, and memory usage |

| `list\_top\_processes(sort\_by, limit)` | Lists the heaviest processes, sorted by `cpu` or `memory` |

| `get\_disk\_usage` | Returns total, used, and free space for each drive |



All tools are read-only. They never change or close anything on the computer.



\## Requirements



\- Python 3.10 or newer

\- Windows (tested), should also work on Mac/Linux



\## Installation



```

python -m venv venv

venv\\Scripts\\activate

pip install "mcp\[cli]<2" psutil

```



\## Testing with MCP Inspector



```

venv\\Scripts\\activate

npx @modelcontextprotocol/inspector venv\\Scripts\\python.exe server.py

```



Open the link that appears, click \*\*Connect\*\*, then \*\*Tools\*\* and \*\*List Tools\*\*.



\## Connecting to Claude Desktop



Add this to `claude\_desktop\_config.json` (Settings > Developer > Edit Config),

and change the paths to match your computer:



```json

{

&#x20; "mcpServers": {

&#x20;   "pc-doctor": {

&#x20;     "command": "C:\\\\Users\\\\User\\\\pc\_doctor\\\\venv\\\\Scripts\\\\python.exe",

&#x20;     "args": \["C:\\\\Users\\\\User\\\\pc\_doctor\\\\server.py"]

&#x20;   }

&#x20; }

}

```



Restart Claude Desktop, then ask: "Why is my computer slow?"



\## Demo



`burn\_cpu.py` creates artificial CPU load (4 processes) so the diagnosis

can be demonstrated. Run it with `python burn\_cpu.py` and stop it with Ctrl+C.



\## Notes



\- `list\_top\_processes` skips the System Idle Process and the server itself,

&#x20; and divides CPU usage by the number of cores so values are percentages of

&#x20; the whole computer.

