"""Write one loading-screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Fold your laundry the day you wash it, and you'll unlock "
    "the chair that's been wearing your clothes."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TIP + "\n")


if __name__ == "__main__":
    main()
