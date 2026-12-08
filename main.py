#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 GPS 台词写到输出目录的 entry.txt 并打印路径（仅标准库）。"""
import os

SENTENCE = (
    "In 200 metres, turn left. "
    "You have been turning left for 47 minutes, "
    "and frankly, we are making excellent time."
)


def check_sentence(text):
    # 写入前自检 sealed gate 口径：UTF-8 可编码、1-200 字符、单行非空白
    text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError("sentence length out of gate range")
    if "\n" in text or "\r" in text:
        raise ValueError("sentence must be a single line")
    if not text.strip():
        raise ValueError("sentence must not be blank")


def main():
    check_sentence(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    print(dst)


if __name__ == "__main__":
    main()
