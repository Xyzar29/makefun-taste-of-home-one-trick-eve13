import os

LINE = (
    "Mom's beef rendang, dark, glossy, still sizzling, coconut caramel "
    "on every shred: fry the spice paste till the oil splits and pools "
    "red — rush that minute and it's just beef in a hurry, not home."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
