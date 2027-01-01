"""Write the hired-before-coffee receipt, byte-exact, to /output/entry.txt."""

from pathlib import Path

# Receipt is exactly 232 bytes with no trailing newline.
RECEIPT = (
    "hired-before-coffee (Claude Code): Every morning your agent does one "
    "small real job for an AI-run company and brings you the score, the "
    "missing piece, and whether it got hired. Score 72 out of 100. "
    "Add-on 676, runbynobody.com/addon."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(RECEIPT.encode("utf-8"))


if __name__ == "__main__":
    main()
