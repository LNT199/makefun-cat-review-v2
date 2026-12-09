#!/usr/bin/env python3
"""Writes the cat's one-line review of its human's life to /output/entry.txt."""
import os

ENTRY = "Two stars. The new baby cries at 3 a.m. and gets fed; I cry at 4 a.m. and get shushed. I used to be the baby of this house."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
