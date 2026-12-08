"""GPS competition entry builder.

Writes the fixed competition sentence to entry.txt in the output
directory selected by MAKEFUN_OUTPUT_DIR (default: /output).
"""

import os

SENTENCE = "In 200 metres, turn left. You have been turning left for 47 minutes, and frankly, we are making excellent time."


def check_sentence(sentence):
    if not sentence:
        raise ValueError("sentence must not be empty")
    if sentence != sentence.strip():
        raise ValueError("sentence must not have leading or trailing whitespace")
    if not sentence.endswith("."):
        raise ValueError("sentence must end with a period")
    if any(ord(char) < 32 or ord(char) > 126 for char in sentence):
        raise ValueError("sentence must contain printable ASCII characters only")
    return True


def main():
    check_sentence(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    with open(entry_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != SENTENCE + "\n":
        raise ValueError("entry.txt content does not match the expected sentence")
    print(entry_path)


if __name__ == "__main__":
    main()
