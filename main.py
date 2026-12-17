import os

LINE = "2 AM family group chat alert: fourth opening, 3 pickles inspected, none promoted to dinner."


def main():
    assert 1 <= len(LINE) <= 180
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
