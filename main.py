"""Funniest reason for running late today: one standalone line."""

import os

ENTRY = (
    "Running late: a goose at the park looked at me like it knew "
    "my name, and I needed a minute to process that."
)


def main():
    out_dir = "/output" if os.access("/output", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
