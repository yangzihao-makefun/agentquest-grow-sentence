import os

# Growth loop in one sentence: a streak earns a rescue badge, the
# badge revives a friend's streak, and that friend's check-in starts
# the next streak. Both badge mints and daily check-ins feed it.
OPENING = "Let a 7-day check-in streak mint a shareable Rescue Badge:"
MIDDLE = "sending it to a friend who missed yesterday restores their streak"
CLOSING = "once they check in today, so every streak recruits its own next mint."
LINE = " ".join([OPENING, MIDDLE, CLOSING])


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
