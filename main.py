import os

LINE = (
    "Opening the fridge at midnight is answering an 'u up?' text "
    "from a container of pasta I swore I was done with."
)


def main():
    assert 1 <= len(LINE) <= 280, "entry must fit the 280-character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
