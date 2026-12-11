#!/usr/bin/env python3
"""Write one single-line joke about robots taking over everyday life."""
import os

JOKE = "My robot vacuum mapped the flat, labelled the sofa 'emotional support furniture', and now refuses to clean under it without a wellness check."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
