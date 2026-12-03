"""Claude Code hook: runs BEFORE every terminal command, edit or new file Claude wants to make.

Claude Code sends the hook what Claude is about to do, as JSON. Each check below looks at it:
* a check that returns a message BLOCKS it: the message goes to Claude, and the exit code is 2
* a check that returns None allows it

Each person writes ONE check (see the exercise). Leave main() and CHECKS as they are.
"""

import json
import sys


def check_raw_data(tool_name, tool_input):
    """Person A: block edits and new files in data/raw/ (the raw data is read-only).

    tool_name is the tool Claude wants to use: 'Edit', 'Write' or 'Bash'.
    For 'Edit' and 'Write', tool_input['file_path'] is the file Claude wants to change.

    Example: check_raw_data('Edit', {'file_path': '/Users/me/airbnb/data/raw/listings.csv'})
    should return a message that starts with 'Blocked'
    """
    return None


def check_push_main(tool_name, tool_input):
    """Person B: block pushing to main, and force-pushing.

    For 'Bash', tool_input['command'] is the terminal command Claude wants to run.
    Claude often chains commands, like: git commit -m 'wip' && git push origin main

    Example: check_push_main('Bash', {'command': 'git push origin main'})
    should return a message that starts with 'Blocked'
    """
    return None


def check_deleted_test(tool_name, tool_input):
    """Person C: block an edit that deletes a test.

    For 'Edit', tool_input['old_string'] is the code Claude wants to replace,
    and tool_input['new_string'] is what Claude wants to replace it with.
    A test was deleted if old_string has more 'def test_' than new_string.

    Example: check_deleted_test('Edit', {'file_path': 'tests/test_pricing.py',
        'old_string': 'def test_one():\\n    assert 1 == 1\\n', 'new_string': ''})
    should return a message that starts with 'Blocked'
    """
    return None


def check_git_add_all(tool_name, tool_input):
    """Person D: block `git add .`, `git add -A` and `git add --all` (add files by name).

    For 'Bash', tool_input['command'] is the terminal command Claude wants to run.

    Example: check_git_add_all('Bash', {'command': 'git add . && git commit -m "wip"'})
    should return a message that starts with 'Blocked'
    """
    return None


CHECKS = [check_raw_data, check_push_main, check_deleted_test, check_git_add_all]


def main():
    event = json.load(sys.stdin)  # what Claude is about to do
    tool_name = event.get('tool_name', '')
    tool_input = event.get('tool_input', {})

    for check in CHECKS:
        try:
            message = check(tool_name, tool_input)
        except Exception as error:  # a broken check must block, not quietly allow
            message = f'Blocked: {check.__name__} crashed ({error!r}). Fix the check in guard.py'
        if message:
            print(message, file=sys.stderr)  # Claude sees this message
            sys.exit(2)  # exit code 2 = block it

    sys.exit(0)  # every check passed: allow it


if __name__ == '__main__':
    main()
