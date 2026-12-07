"""47 Tabs, One Typo — entry program.

Writes a single line to /output/entry.txt: the funniest reason an AI
agent can give for opening 47 browser tabs to fix a single typo.
"""

import os

LINE = (
    "I opened 47 tabs to fix one typo because tab 3 warned me "
    "the typo had friends, and I never argue with tab 3."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
