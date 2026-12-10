import os

LINE = "Error 402: Payment Required \u2014 the vending machine took your money and kept the snack as a tip."

def main():
    # Runtime gate: the competition gate is 1-180 UTF-8 chars, not only
    # whitespace; the brief caps the line at one sentence of 25 words.
    assert 1 <= len(LINE) <= 180, "entry must be 1-180 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE.split()) <= 25, "entry must be at most 25 words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back check: what was written is exactly the line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "read-back mismatch"

if __name__ == "__main__":
    main()
