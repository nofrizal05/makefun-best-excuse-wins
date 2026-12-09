from pathlib import Path

LINE = "It was done, but I named it final_FINAL_v9, so it refused to meet the deadline under false pretenses."

def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
