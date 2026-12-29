import os

# One sentence, in the umbrella's own voice: a resignation, not an accident.
# The gate wants /output/entry.txt, UTF-8, 1-200 characters; printing alone
# never reaches the judge, so write the file (and keep the print for logs).
SENTENCE = (
    "I didn't break, I resigned mid-storm: after three winters dripping in "
    "your hallway and lent out like a spare, I folded inside out so you'd "
    "buy the big one and stop sheltering groceries under me."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(SENTENCE)
print(SENTENCE)
