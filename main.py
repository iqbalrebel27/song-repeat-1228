import os

ENTRY = (
    "Sundays at 4, Grandpa Joe forgets my name but mouths 'take me home' in "
    "'Country Roads'; my thumb replays the chorus 6 times, and his nurses "
    "now queue it before his medicine."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
