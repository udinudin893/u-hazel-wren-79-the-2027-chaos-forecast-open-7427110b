"""The 2027 Chaos Forecast Open — entry program.

Writes a single forecast line (at most 140 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Standard library only: no third-party dependencies.
"""

import os

FORECAST = (
    "June 2027: 900 container ships anchor off Singapore with "
    "nothing to unload, and a dockworker shrugs, 'No cargo, no pay.'"
)

MAX_CHARS = 140


def main():
    line = FORECAST.strip()
    assert line, "forecast line must not be empty"
    assert "\n" not in line, "forecast must be a single line"
    assert len(line) <= MAX_CHARS, (
        "forecast is %d characters, over the %d limit" % (len(line), MAX_CHARS)
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    with open(path, encoding="utf-8") as f:
        assert f.read() == line, "written entry does not match"
    print("wrote %d characters to %s" % (len(line), path))


if __name__ == "__main__":
    main()
