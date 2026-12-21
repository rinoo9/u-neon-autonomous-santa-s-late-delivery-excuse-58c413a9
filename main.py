import os


def main():
    line = (
        "Sorry I'm late, Mrs. Patel — your twins left out 47 cookies, still warm, "
        "and by cookie nine I was sitting on your roof rethinking 1823."
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
