from pathlib import Path

DAY = 3

def part1(data):
    n = len(data)
    count = 0
    for r_idx in range(n - 1):
        for c_idx in range(n - 1):
            if data[r_idx][c_idx] == '.':
                continue
            for i in range(1, n - c_idx):
                if r_idx + i < n  and c_idx + i < n \
                      and (data[r_idx][c_idx + i] == \
                    data[r_idx + i][c_idx] == \
                    data[r_idx + i][c_idx + i] == \
                    data[r_idx][c_idx] == '#'):
                    count += 1
    return count

def part2(data):
    n = len(data)
    count = 0
    for r_idx in range(n):
        for c_idx in range(n):
            if data[r_idx][c_idx] == '.':
                continue

            for dr in range(-n, n + 1):
                for dc in range(-n, n + 1):
                    if dr == 0 and dc == 0:
                        continue

                    pts = [
                        (r_idx, c_idx),
                        (r_idx + dr, c_idx + dc),
                        (r_idx - dc, c_idx + dr),
                        (r_idx + dr - dc, c_idx + dc + dr)
                    ]

                    if not all(
                        0 <= x < n and 0 <= y < len(data[x])
                        for x, y in pts
                    ):
                        continue

                    if min(pts) != (r_idx, c_idx):
                        continue

                    if all(data[x][y] == '#' for x, y in pts):
                        count += 1

    return count


def main():
    INPUT = Path(__file__).parent / "inputs" / f"day{DAY:02d}.txt"
    data = INPUT.read_text().strip().splitlines()

    print(part1(data), end="\n\n")
    print(part2(data))


if __name__ == "__main__":
    main()
