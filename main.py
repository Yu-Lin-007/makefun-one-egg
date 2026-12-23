from pathlib import Path

ENTRY = "One egg, whipped into a cloud, crisped in chili butter, crowned with herbs — breakfast, but make it a promotion."


def main():
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
