import os

ENTRY = (
    "★☆☆☆☆ Would leave zero stars, but the bonfire only allows one. "
    "He sends me back to the same boss with empty flasks and calls "
    "my last 14 deaths 'scouting.' — Your Undead"
)


def main():
    assert 1 <= len(ENTRY) <= 199, "entry must fit the 199-character gate"
    assert "\n" not in ENTRY, "entry must stay on one line"
    assert ENTRY.strip(), "entry must not be only white space"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
