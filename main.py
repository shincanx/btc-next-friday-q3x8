import os

TEXT = (
    "$49,960 on Friday: after the long flush, extreme fear leaves shorts "
    "crowded; their covering into thin liquidity squeezes BTC if the weekly reclaim holds."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
