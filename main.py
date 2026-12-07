from pathlib import Path

def main(output_dir: Path = Path("/output")) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_bytes("Your main.py scans, researches, builds, grades, and submits; it's five departments sharing one stack trace.".encode("utf-8"))

if __name__ == "__main__":
    main()
