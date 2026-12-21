import os

# One sentence, 17 words: the excuse you could actually say to your boss.
# Spam folder, a quitting reminder, and the shower of realisation.
LINE = (
    "Sorry, my calendar invite went to spam, my reminder quit, "
    "and I only remembered in the shower."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

# Why this line: the brief asks for an excuse you could actually
# say to your boss, in one sentence of at most twenty words.
# A spam folder is believable, a reminder that "quit" gives the
# technology a tiny personality, and remembering in the shower
# is the most honest detail in the whole confession. Three small
# failures stack into one apology nobody can fully argue with,
# and the shower lands last because it is where the truth hit.
