#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life.

The joke: a robot vacuum that has mapped the flat starts passing
judgement on the furniture, and refuses to clean under the sofa
until it has done a wellness check on it.
"""
import os

JOKE = "My robot vacuum mapped the flat, labelled the sofa 'emotional support furniture', and now refuses to clean under it without a wellness check."

OUTPUT_PATH = "/output/entry.txt"

def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
