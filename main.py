import os, sys

def count(line):
    n = 1
    quoted = False
    i = 0
    while i < len(line):
        c = line[i]
        if c == '"':
            if quoted and i + 1 < len(line) and line[i + 1] == '"':
                i += 2
                continue
            quoted = not quoted
        elif c == ',' and not quoted:
            n += 1
        i += 1
    return n

def run(data):
    text = data.decode('utf-8')
    lines = text.split('\n')
    if lines and lines[-1] == '':
        lines.pop()
    return ''.join(f"{count(line.rstrip('\r'))}\n" for line in lines).encode()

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
