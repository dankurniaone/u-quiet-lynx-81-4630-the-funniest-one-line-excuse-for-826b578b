import os
from pathlib import Path

LINE = (
    "I remembered at 9am and waited for your mom to post the baby photo "
    "so I could comment like I'd known all along; she betrayed us both."
)


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir))
    targets.append(Path("/output"))
    targets.append(Path("./output"))
    for folder in targets:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
