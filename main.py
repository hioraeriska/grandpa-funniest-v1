import os
from pathlib import Path

# One grandpa text: a small power move, three escalating bribes,
# and a two-word deadpan verdict.
BEATS = (
    "Update: changed the WiFi password to AskGrandpaNicely at 9:17.",
    "Marcus brought coffee, Priya brought donuts, Uncle Joe brought $10.",
    "It works.",
)
LINE = " ".join(BEATS)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
