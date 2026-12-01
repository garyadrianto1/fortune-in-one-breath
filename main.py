import os


def main():
    line = "The notifications will wait; the people you love will not."
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    out_path = os.path.join(out_dir, "entry.txt")
    nbytes = len(line.encode("utf-8"))
    assert 1 <= nbytes <= 80
    with open(out_path, "wb") as f:
        f.write(line.encode("utf-8"))


if __name__ == "__main__":
    main()
