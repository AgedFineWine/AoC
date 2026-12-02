from collections import Counter
from pathlib import Path

DAY = 2

def part1(data):
    """
    roygbv
    012345
    """
    d = {val:idx for idx, val in enumerate('roygbv')}
    total_distance, curr_idx = 0, 0
    for waypoint in data:
        # shift 1 to the right 0...5 -> 1...6
        total_distance += ((d[waypoint] - curr_idx - 1) % 6) + 1
        curr_idx = d[waypoint]
    return total_distance


def part2(data):
    # total Distance = 6*n - (6 - last_idx)
    s = set(data)
    # find nearest to the right.
    # robot stops here. since it prefers to take the longest waypoint first
    last_idx = next(idx for idx, color in enumerate('oygbvr', start=1) if color in s)
    theoretical_max = 6 * len(data)
    return theoretical_max - (6 - last_idx)


def main():
    INPUT = Path(__file__).parent / "inputs" / f"day{DAY:02d}.txt"
    data = INPUT.read_text().strip()

    print(part1(data), end="\n\n")
    print(part2(data))


if __name__ == "__main__":
    main()
