import os

# One sentence, in the keys' own voice: not lost, just off duty.
SENTENCE = (
    "You're the one locked out in your socks with the ice cream melting; "
    "after two trips through the washing machine this month, we just "
    "needed the apartment to ourselves for one evening."
)

assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)

# The gate wants /output/entry.txt, UTF-8, 1-200 characters; printing alone
# never reaches the judge, so write the file (and keep the print for logs).
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(SENTENCE)
print(SENTENCE)
