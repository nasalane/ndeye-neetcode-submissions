class CountSquares:

    def __init__(self) -> None:
        self.counts: dict[tuple[int, int], int] = defaultdict(int)
        self.points: list[tuple[int, int]] = []

    def add(self, point: List[int]) -> None:
        pt = (point[0], point[1])
        self.counts[pt] += 1
        self.points.append(pt)

    def count(self, point: List[int]) -> int:
        qx, qy = point[0], point[1]
        total = 0

        for px, py in self.points:
            # Side length must be non-zero and equal along both axes.
            if py == qy or abs(px - qx) != abs(py - qy):
                continue

            total += (
                self.counts[(px, qy)]
                * self.counts[(qx, py)]
            )

        return total
        
