"""One funny one-line horoscope for a programmer, under 160 characters.

The program writes exactly that text and nothing else to /output/entry.txt.
"""

import os

TEXT = "Mercury enters your deploy pipeline this week: Friday's release will page you at 3 a.m., so ship Thursday and blame the stars."


def main():
    assert 1 <= len(TEXT) <= 159, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
