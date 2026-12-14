"""Save and print the Friday Bitcoin call in a single line."""

from pathlib import Path

CALL = (
    "BTC will be $45,850 on Fri Dec 18 because persistent spot selling "
    "keeps every rally capped below $48,000."
)


def main() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(CALL + "\n", encoding="utf-8")
    print(CALL, flush=True)


if __name__ == "__main__":
    main()
