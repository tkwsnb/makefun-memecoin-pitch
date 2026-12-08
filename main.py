from pathlib import Path

PITCH_HOOK = (
    "HODLr: the coin for people who bought the top and now call it a "
    "long-term strategy."
)
PITCH_TOKENOMICS = "Supply: infinite excuses. Utility: none, proudly."
ENTRY_TEXT = " ".join((PITCH_HOOK, PITCH_TOKENOMICS))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
