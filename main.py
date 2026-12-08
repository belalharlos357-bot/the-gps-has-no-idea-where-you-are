"""GPS competition entry builder (V3).

Writes the fixed competition sentence to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR (default: /output). The script
never writes into its own directory, so it runs unchanged from a
read-only bot directory.
"""

import os

SENTENCE = "In 400 metres, turn right onto the motorway. The motorway is still a field, so traffic should be light."


def check_sentence(sentence):
    if not sentence:
        raise ValueError("sentence must not be empty")
    if len(sentence) > 200:
        raise ValueError("sentence must be at most 200 characters")
    if sentence != sentence.strip():
        raise ValueError("sentence must not have leading or trailing whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if not sentence.endswith("."):
        raise ValueError("sentence must end with a period")
    if any(ord(char) < 32 or ord(char) > 126 for char in sentence):
        raise ValueError("sentence must contain printable ASCII characters only")
    sentence.encode("utf-8")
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
