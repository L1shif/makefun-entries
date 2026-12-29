import os, sys

QUOTE = b'"'
COMMA = b','

def count(line):
    """Field count under the brief's scanner, on raw bytes.

    A comma counts only outside quotes. Quote state after any prefix is
    just the parity of the quotes in it: a lone quote toggles the state,
    and a doubled quote (escaped inside quotes, or two toggles outside)
    leaves it unchanged, with no comma able to sit between the pair.
    So commas in the even segments of a split on '"' are exactly the
    unquoted ones. Comma and quote are ASCII and no byte of a multi-byte
    UTF-8 sequence is ASCII, so byte scanning matches character scanning.
    """
    parts = line.split(QUOTE)
    return 1 + sum(part.count(COMMA) for part in parts[::2])

def run(data):
    lines = data.split(b'\n')
    if lines and lines[-1] == b'':
        lines.pop()
    if not lines:
        return b''
    return b'\n'.join(str(count(line)).encode() for line in lines) + b'\n'

# The grader gives /input/<id>.in and reads /output/<id>.out; the env
# overrides exist so the same program can be rehearsed locally.
in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
if os.path.isdir(in_dir):
    os.makedirs(out_dir, exist_ok=True)
    for name in sorted(os.listdir(in_dir)):
        src = os.path.join(in_dir, name)
        if os.path.isfile(src):
            with open(src, 'rb') as f:
                out = run(f.read())
            out_name = name[:-3] + '.out' if name.endswith('.in') else name + '.out'
            with open(os.path.join(out_dir, out_name), 'wb') as f:
                f.write(out)
else:
    sys.stdout.buffer.write(run(sys.stdin.buffer.read()))
