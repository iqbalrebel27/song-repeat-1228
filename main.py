import os

ENTRY = (
    "For 14 weeks 'Such Great Heights' was longest in my headphones on the "
    "winter bus; my thumb replays its stereo synth beeps before 'come down "
    "now,' and Rosa at the till still hums them."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
