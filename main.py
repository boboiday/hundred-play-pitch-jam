#!/usr/bin/env python3
"""Writes a single original game pitch, exactly four lines, to /output/entry.txt."""

import os

PITCH = "Postman of the Shifting Streets\nEvery dawn the houses of Brindlewick shuffle streets, so the postman must relearn his own town before the letters go stale.\nIn the first thirty seconds you read the pigeon note, match three letters to their door-knock patterns, and sprint the first street before the fog eats the addresses.\nEach dawn deals a new street order and forty fresh letters, and one resident has moved house without telling anyone. Find them, and the town entrusts you with its oldest secret."

OUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PITCH + "\n")
    print(PITCH)


if __name__ == "__main__":
    main()
