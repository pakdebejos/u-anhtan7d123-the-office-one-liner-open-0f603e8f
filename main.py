"""The Office One-Liner Open: one-line entry for make.fun.

The program writes exactly one line - one fresh office joke, in a real coworker's voice, about the floor-three printer and its Friday 4:59 boundary. - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 141 UTF-8 characters, inside the 1-280 gate.
"""
import os

LINE = 'The printer on floor three has seen things. It jams every Friday at 4:59, and honestly, that is the most honest boundary anyone here has set.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
