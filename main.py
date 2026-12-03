"""Write and validate the deterministic Name the Final Boss entry."""

from pathlib import Path


ENTRY = b"Godshatter"
OUTPUT_PATH = Path("/output/entry.txt")


def write_entry():
    """Write the entry bytes without a trailing newline."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY)


def validate():
    """Run the writer and confirm the exact output bytes and length."""
    try:
        write_entry()
        content = OUTPUT_PATH.read_bytes()
    except OSError as error:
        print(f"FAIL: {error}")
        return False
    if content == b"Godshatter" and len(content) == 10:
        print("PASS: /output/entry.txt contains exactly b'Godshatter' (10 bytes).")
        return True
    print(f"FAIL: expected b'Godshatter' (10 bytes), got {content!r} ({len(content)} bytes).")
    return False


if __name__ == "__main__":
    write_entry()
    raise SystemExit(0 if validate() else 1)
