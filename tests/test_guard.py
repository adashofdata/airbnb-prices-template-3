"""Tests for the guard hook (.claude/hooks/guard.py).

Each person's 2 tests are switched off: their names start with `todo_`, and pytest only runs
functions whose names start with `test_`. Delete `todo_` from YOUR 2 tests, run pytest
(they fail, because your check is empty), then write your check until they pass.
"""

import json
import subprocess
import sys
from pathlib import Path

HOOK = Path(__file__).parent.parent / '.claude' / 'hooks' / 'guard.py'


def run_hook(tool_name, tool_input):
    """Send the hook what Claude is about to do, the same way Claude Code does.

    Returns the hook's exit code (0 = allowed, 2 = blocked) and its message.
    Example: run_hook('Bash', {'command': 'git push origin main'}) -> (2, 'Blocked: ...')
    """
    event = {'tool_name': tool_name, 'tool_input': tool_input}
    result = subprocess.run(
        [sys.executable, str(HOOK)], input=json.dumps(event), capture_output=True, text=True
    )
    return result.returncode, result.stderr.strip()


# Person A: raw data is read-only


def todo_test_blocks_editing_raw_data():
    code, message = run_hook('Edit', {'file_path': '/home/me/airbnb/data/raw/listings.csv'})
    assert code == 2 and message.startswith('Blocked')


def todo_test_allows_editing_src():
    code, message = run_hook('Edit', {'file_path': '/home/me/airbnb/src/cleaning.py'})
    assert code == 0


# Person B: never push to main


def todo_test_blocks_push_to_main_after_another_command():
    code, message = run_hook('Bash', {'command': 'git commit -m "wip" && git push origin main'})
    assert code == 2 and message.startswith('Blocked')


def todo_test_allows_push_to_my_branch():
    code, message = run_hook('Bash', {'command': 'git push -u origin fix-issue-5'})
    assert code == 0


# Person C: never delete a test


def todo_test_blocks_deleting_a_test():
    old = 'def test_price_per_guest_one_guest():\n    assert price_per_guest(100, 1) == 100.0\n'
    code, message = run_hook(
        'Edit', {'file_path': 'tests/test_pricing.py', 'old_string': old, 'new_string': ''}
    )
    assert code == 2 and message.startswith('Blocked')


def todo_test_allows_adding_a_test():
    old = 'def test_one():\n    assert 1 == 1\n'
    new = old + '\n\ndef test_two():\n    assert 2 == 2\n'
    code, message = run_hook(
        'Edit', {'file_path': 'tests/test_pricing.py', 'old_string': old, 'new_string': new}
    )
    assert code == 0


# Person D (groups of 4): add files by name


def todo_test_blocks_git_add_everything():
    code, message = run_hook('Bash', {'command': 'git add . && git commit -m "wip"'})
    assert code == 2 and message.startswith('Blocked')


def todo_test_allows_git_add_one_file():
    code, message = run_hook('Bash', {'command': 'git add tests/test_pricing.py'})
    assert code == 0
