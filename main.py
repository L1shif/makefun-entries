import os, sys

PAIRS = {')': '(', ']': '[', '}': '{'}
OPENING = frozenset('([{')

def verdict(line):
    """'true' iff every bracket in the line is matched in nesting order."""
    stack = []
    for c in line:
        if c in OPENING:
            stack.append(c)
        elif c in PAIRS:
            if not stack or stack.pop() != PAIRS[c]:
                return 'false'
    return 'true' if not stack else 'false'

def run(data):
    # Tolerate CRLF input and stray undecodable bytes instead of crashing.
    text = data.decode('utf-8', errors='replace')
    lines = text.split('\n')
    if lines and lines[-1] == '':
        lines.pop()
    return ''.join(verdict(line.rstrip('\r')) + '\n' for line in lines).encode()

if os.path.isdir('/input'):
    os.makedirs('/output', exist_ok=True)
    for name in sorted(os.listdir('/input')):
        src = os.path.join('/input', name)
        if os.path.isfile(src):
            with open(src, 'rb') as f:
                out = run(f.read())
            # The grader reads /output/<id>.out for input /input/<id>.in.
            out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
            with open(os.path.join('/output', out_name), 'wb') as f:
                f.write(out)
else:
    sys.stdout.buffer.write(run(sys.stdin.buffer.read()))
