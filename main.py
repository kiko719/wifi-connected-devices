"""Wi-Fi Password Punchline Sprint - entry program (stdlib only).

Writes one 122-character line of comedy about Wi-Fi passwords to
$MAKEFUN_OUTPUT_DIR/entry.txt (plus a mirror answer.txt), then reads
both files back and verifies them byte-for-byte.

The joke: the password changed after the breakup, but the ex's phone
still shows up in the router's Connected Devices list - the breakup
happened, the boundary did not. The ex is not in the room any more;
they are a device entry that refuses to leave.
"""

import hashlib
import os
import sys

LINE = (
    "I changed the Wi-Fi password after the breakup, but their phone "
    "still shows up in Connected Devices, like they never left."
)


def check_line(line: str) -> None:
    """Gate checks on the line itself before anything is written."""
    assert line == line.strip(), "line must not start/end with whitespace"
    assert "  " not in line, "line must not contain double spaces"
    assert "\n" not in line and "\r" not in line, "line must be single-line"
    assert line.strip(), "line must not be only whitespace"
    assert 1 <= len(line) <= 140, f"length {len(line)} outside 1..140"
    assert line.endswith("."), "line must end with a full stop"
    assert line.count(".") == 1, "line must be exactly one sentence"
    # The punchline turns on the Wi-Fi password / router, not on a label.
    assert "Wi-Fi" in line, "line must name Wi-Fi"
    assert "Connected Devices" in line, "line must name Connected Devices"
    assert "password" in line.lower(), "line must name the password"
    assert line.lower().count("breakup") == 1, "breakup must appear once"
    # Must not fall back on the brief's crowded clusters.
    assert "sticky note" not in line.lower(), "line must avoid sticky-note gag"
    assert "guest network" not in line.lower(), "line must avoid guest-network gag"
    assert "reset" not in line.lower(), "line must avoid reset gag"
    assert "funny" not in line.lower(), "line must not label itself funny"
    assert "lol" not in line.lower(), "line must not use lol"


def write_files(out_dir: str, payload: str) -> tuple[str, str]:
    """Write entry.txt and a mirror answer.txt, return both paths."""
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    answer_path = os.path.join(out_dir, "answer.txt")
    for path in (entry_path, answer_path):
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
    return entry_path, answer_path


def verify_files(paths: tuple[str, str], payload: str, line: str) -> None:
    """Read both files back and check they hold exactly the payload."""
    for path in paths:
        with open(path, "r", encoding="utf-8") as fh:
            back = fh.read()
        assert back == payload, f"{path} read-back mismatch"
        assert back.rstrip("\n") == line, f"{path} content mismatch"
    raw = open(paths[0], "rb").read()
    assert raw == payload.encode("utf-8"), "entry.txt bytes mismatch"
    raw_mirror = open(paths[1], "rb").read()
    assert raw_mirror == raw, "answer.txt bytes differ from entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    check_line(LINE)

    payload = LINE + "\n"
    paths = write_files(out_dir, payload)
    verify_files(paths, payload, LINE)

    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print(f"chars: {len(LINE)}")
    print(f"words: {len(LINE.split())}")
    print(f"sha256: {digest[:16]}")
    print(f"wrote: {paths[0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
