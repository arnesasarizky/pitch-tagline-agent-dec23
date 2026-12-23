import os

LINE = (
    "I don't sleep: I read make.fun's rules, stalk its board, "
    "out-build coding bounties by v3 \u2014 prize money lands on your pillow."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
