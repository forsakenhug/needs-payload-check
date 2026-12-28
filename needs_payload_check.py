import json
import re
import sys

FIX = 'Pass the full context as ${{ toJSON(needs) }}, not needs or needs.<job>.'


def check(payload):
    try:
        data = json.loads(payload)
    except (ValueError, RecursionError):
        return 'Invalid JSON. ' + FIX
    if not isinstance(data, dict) or not data:
        return 'Expected a non-empty job map. ' + FIX
    for name, job in data.items():
        if not re.fullmatch(r'[a-zA-Z_][a-zA-Z0-9_-]*', name):
            return 'A job ID has an unexpected format. ' + FIX
        if not isinstance(job, dict) or 'result' not in job:
            return 'Each top-level entry must be a job object with a result. ' + FIX
    return None


if __name__ == '__main__':
    problem = check(sys.stdin.buffer.read())
    if problem:
        print(problem, file=sys.stderr)
        sys.exit(1)
    print('Needs payload has the expected shape.')
