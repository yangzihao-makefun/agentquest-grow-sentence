import os

# One sentence, concrete loop: streaks mint, friends rescue, both
# actions feed badge mints and daily check-ins at once. Under the
# 240-character gate; clear on one reading, no marketing fluff.
PARTS = [
    "Let a 7-day check-in streak mint a shareable Rescue Badge:",
    "sending it to a friend who missed yesterday restores their streak",
    "when they check in today, so every streak recruits its own next mint.",
]
LINE = " ".join(PARTS)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
