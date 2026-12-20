import os


def dog_text():
    return (
        "hi it's Biscuit. i ordered $18 of nuggets on your card, "
        "Dave's been at the gate 6 mins and won't hand them to a dog. "
        "pls come tell him it was your idea"
    )


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(dog_text() + "\n")
    os.chmod(path, 0o644)
    print(dog_text())


if __name__ == "__main__":
    main()
