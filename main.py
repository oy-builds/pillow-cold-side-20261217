"""Write the pillow's midnight text to /output/entry.txt."""

import os

LINE = (
    "You flipped me twice hunting the cold side; "
    "congratulations, your drool has now visited both."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.endswith(".")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
