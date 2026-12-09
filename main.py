"""Funniest one-sentence proof of being human, not a robot.

Writes one sentence of exactly 25 words to /output/entry.txt.
"""
import os

LINE = "I once cried over a dropped ice cream, argued with my GPS for twenty minutes, and still blame the Wi-Fi when I lose an argument."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
