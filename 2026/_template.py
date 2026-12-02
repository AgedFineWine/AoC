from pathlib import Path

DAY = 1 # TODO: REMEMBER TO CHANGE THIS

def part1(data):
    pass


def part2(data):
    pass


def main():
    INPUT = Path(__file__).parent / "inputs" / f"day{DAY:02d}.txt"
    data = INPUT.read_text().strip().splitlines()

    print(part1(data), end="\n\n")
    print(part2(data))


if __name__ == "__main__":
    main()
