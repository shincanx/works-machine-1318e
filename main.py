import os

# The excuse: the environment is the documentation, and nobody
# wants to open that folder to check.
TEXT = "The README is short because the setup is: one laptop, one timezone set to 2019, and a folder called final_REAL_v7 that I am emotionally unable to explain."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
