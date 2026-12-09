"""make.fun entry: One Line, One Excuse — The AI Runs Late.

Writes a single one-line excuse to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output), encoded as UTF-8.
"""

import os

LINE = "Sorry I'm late: I asked myself for a status update and received 4,000 tokens on traffic, weather, and my own uncertainty."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
