"""Print one line holding a complete tiny story."""

import os

MAX_CHARS = 240

STORY = (
    "On his last night after thirty years, the lighthouse keeper signed "
    "the log 'all quiet' as always\u2014then a ship flashed 'we see you,' "
    "and he added, 'heard at last.'"
)


def checked(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"story must be 1 to {MAX_CHARS} characters")
    if "\n" in text or text != text.strip() or not text:
        raise ValueError("story must be one non-empty line, unpadded")
    return text


def main():
    text = checked(STORY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    main()
