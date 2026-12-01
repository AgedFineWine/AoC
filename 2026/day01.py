from pathlib import Path

import numpy as np

DAY = 1


def part1(data):
    data = np.array(data).astype(np.int16)
    values, counts = np.unique(data, return_counts=True)
    top_three = values[np.argsort(counts, descending=True)[:3]]
    return np.prod(top_three)


def part2(data):
    data = np.array(data).astype(np.int16)
    values, counts = np.unique(data, return_counts=True)
    top_three = values[np.argsort(counts, descending=False)[:3]]
    return np.prod(top_three)


def main():
    INPUT = Path(__file__).parent / "inputs" / f"day{DAY:02d}.txt"
    data = INPUT.read_text().strip().splitlines()

    print(part1(data), end="\n\n")
    print(part2(data))


if __name__ == "__main__":
    main()
