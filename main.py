"""Certificate Expired Quietly (Dave retired in 2019).

Three calm words of alert, then the root cause nobody put in
the runbook: the renewal notices outlived Dave's employment.
"""

import os

LINE = "Certificate Expired Quietly (Dave retired in 2019)"


def main() -> None:
    # Form first: exactly three words, then the parenthetical reason.
    assert len(LINE) <= 140 and LINE.endswith(")")
    assert len(LINE.split(" (")[0].split()) == 3
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
