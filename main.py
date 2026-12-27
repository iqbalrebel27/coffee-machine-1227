"""Without Greg — one-line coffee machine Monday excuse.

Writes the single entry line to entry.txt inside $MAKEFUN_OUTPUT_DIR,
falling back to the current working directory when the variable is unset.
The output directory is created if needed and is never removed.
"""

import os

LINE = "6:58 Monday roll call: one bean's still in the shower, and the rest won't drip without Greg."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
