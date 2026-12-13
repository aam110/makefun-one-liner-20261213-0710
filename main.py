import os

LINE = (
    "Bitcoin closes Friday, Dec 18 at $48,735: quadruple witching forces "
    "dealers to buy back short hedges into thin holiday books."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
