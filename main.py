from pathlib import Path

LINE = "It was done, but I named it final_FINAL_v9, so it refused to meet the deadline under false pretenses."

def main() -> None:
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > 500:
        raise ValueError(f"entry line too long: {len(line)} chars (max 500)")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
