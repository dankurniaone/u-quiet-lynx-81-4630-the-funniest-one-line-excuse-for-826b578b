import os

LINE = (
    "I ordered your $42 cake three weeks early, then when the bakery called "
    "at 8:12 to confirm, I said 'nice try, scammer,' cancelled it, and "
    "forgot your birthday completely."
)


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.extend(["/output", os.path.join(os.getcwd(), "output")])
    for directory in candidates:
        try:
            write_entry(directory)
        except OSError:
            continue


if __name__ == "__main__":
    main()
