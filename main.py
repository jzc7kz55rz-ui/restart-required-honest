import os

ENTRY = "Restart required: I waited until your 40 tabs, unsaved doc, and one brave thought were all open — now choose between me and everything you love."
MAX_CHARS = 199  # the gate accepts 1..199 characters


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
