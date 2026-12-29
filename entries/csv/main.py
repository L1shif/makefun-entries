import os, sys

COMMA = 0x2C
QUOTE = 0x22

def count(line):
    """Field count under the brief's scanner, on raw bytes.

    Comma and double-quote are ASCII, and no byte of a multi-byte UTF-8
    sequence is ASCII, so scanning bytes gives the same counts as scanning
    characters, without decoding up to 12 MB of text first.
    """
    n = 1
    quoted = False
    i = 0
    end = len(line)
    while i < end:
        c = line[i]
        if c == QUOTE:
            if quoted and i + 1 < end and line[i + 1] == QUOTE:
                i += 2
                continue
            quoted = not quoted
        elif c == COMMA and not quoted:
            n += 1
        i += 1
    return n

def run(data):
    lines = data.split(b'\n')
    if lines and lines[-1] == b'':
        lines.pop()
    return ''.join(f"{count(line)}\n" for line in lines).encode()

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
