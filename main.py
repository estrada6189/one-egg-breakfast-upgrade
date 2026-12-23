import os
from pathlib import Path

ENTRY = (
    "Fry one egg in 1 tsp chili crisp for 90 seconds until the edges turn "
    "lacy and crisp, spoon the hot garlic-chili oil over the runny yolk, "
    "and guard the pan: someone will steal it."
)


def main() -> None:
    # Receipt: 1 tsp, 90 seconds, lacy edges. Escalation: guard the pan.
    assert 1 <= len(ENTRY) < 180, len(ENTRY)
    assert "\n" not in ENTRY and "http" not in ENTRY and "#" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
