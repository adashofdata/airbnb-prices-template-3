"""Claude Code hook: runs every time Claude edits or writes a file.

If the file is Python, ruff formats it, then checks it. Any problems ruff can't fix are
sent back to Claude (exit code 2), so Claude fixes them before moving on.
"""

import json
import subprocess
import sys

event = json.load(sys.stdin)  # Claude Code sends details about the edit as JSON
path = event.get('tool_input', {}).get('file_path', '')

if not path.endswith('.py'):
    sys.exit(0)  # only check Python files

try:
    subprocess.run(['ruff', 'format', path], capture_output=True)
    check = subprocess.run(['ruff', 'check', path], capture_output=True, text=True)
except FileNotFoundError:
    print('ruff is not installed: activate your environment', file=sys.stderr)
    sys.exit(0)

if check.returncode != 0:
    print(f'ruff found style problems in {path}:\n{check.stdout}', file=sys.stderr)
    sys.exit(2)  # exit code 2 = show this message to Claude
