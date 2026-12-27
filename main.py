import os

ENTRY = (
    "11 closing shifts at Rosa's diner, Phoebe Bridgers' 'Motion Sickness' "
    "loops as I mop table 6 at 11:40; my thumb rewinds the breath before "
    "'I hate you for what you did,' and Rosa sings it to the till."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
