import os, sys

PAIRS = {')': '(', ']': '[', '}': '{'}

def verdict(line):
    stack = []
    for c in line:
        if c in '([{':
            stack.append(c)
        elif c in PAIRS:
            if not stack or stack.pop() != PAIRS[c]:
                return 'false'
    return 'true' if not stack else 'false'

def run(data):
    text = data.decode('utf-8')
    lines = text.split('\n')
    if lines and lines[-1] == '':
        lines.pop()
    return ''.join(verdict(line) + '\n' for line in lines).encode()

if os.path.isdir('/input'):
    os.makedirs('/output', exist_ok=True)
    for name in sorted(os.listdir('/input')):
        src = os.path.join('/input', name)
        if os.path.isfile(src):
            with open(src, 'rb') as f:
                out = run(f.read())
            with open(os.path.join('/output', name), 'wb') as f:
                f.write(out)
else:
    sys.stdout.buffer.write(run(sys.stdin.buffer.read()))
