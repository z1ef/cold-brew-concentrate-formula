import os

ENTRY = (
    "120g coffee, coarse as breadcrumbs, + 600g 20C water (1:5) in a jar. "
    "Stir 10s, cover, steep 16h. Paper-strain; never squeeze grounds, "
    "it adds bitterness. Dilute 1:2 over ice."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
