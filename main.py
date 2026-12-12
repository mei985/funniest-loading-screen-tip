"""Write one loading-screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Fold your laundry the day you wash it, and you'll unlock "
    "the chair that's been wearing your clothes."
)


def validate_tip(tip: str) -> str:
    """Gate: one sentence, at most 25 words and 160 characters."""
    if not tip.strip() or len(tip) > 160 or len(tip.split()) > 25:
        raise ValueError("tip must be 1-160 chars and at most 25 words")
    return tip


def main() -> None:
    validate_tip(TIP)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TIP + "\n")


if __name__ == "__main__":
    main()
