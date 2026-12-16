import os

ENTRY = "I told Mrs. Chen next door you died. She left soup. It's mine now. Act dead until Thursday."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Guard: read back and refuse anything outside the one-line, 120-char gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY and "\n" not in written and 1 <= len(written) <= 120


if __name__ == "__main__":
    main()
