'''
Math:
We can use the toolkit, and use the 3d veiws part.
'''
# ---- GEO.3D.views ----
def views_of(heights):
    """heights[r][c] = cubes on square (r, c); rows run back to front, columns left to right.
    Returns (top, front, side): top[r][c] True if covered, front[c] = tallest in column c, side[r] = tallest in row r."""
    R, C = len(heights), len(heights[0])
    top = [[heights[r][c] > 0 for c in range(C)] for r in range(R)]
    front = [max(heights[r][c] for r in range(R)) for c in range(C)]
    side = [max(heights[r][c] for c in range(C)) for r in range(R)]
    return top, front, side

def most_cubes(top, front, side):
    """Largest number of cubes that fits the three views (None if the views do not fit together)."""
    R, C = len(top), len(top[0])
    h = [[min(side[r], front[c]) if top[r][c] else 0 for c in range(C)] for r in range(R)]
    return sum(map(sum, h)) if views_of(h) == (top, front, side) else None

def fewest_cubes(top, front, side):
    """Smallest number of cubes that fits the three views, by a search with pruning (None if impossible)."""
    R, C = len(top), len(top[0])
    cells = [(r, c) for r in range(R) for c in range(C) if top[r][c]]
    last_in_row = {r: max(i for i, (rr, _) in enumerate(cells) if rr == r) for r in range(R) if any(top[r])}
    last_in_col = {c: max(i for i, (_, cc) in enumerate(cells) if cc == c) for c in range(C) if any(top[r][c] for r in range(R))}
    best = [None]
    rowmax, colmax = [0] * R, [0] * C
    def search(i, total):
        if best[0] is not None and total + (len(cells) - i) >= best[0]:
            return                          # every remaining square needs at least one cube
        if i == len(cells):
            if rowmax == list(side) and colmax == list(front): best[0] = total
            return
        r, c = cells[i]
        for v in range(1, min(side[r], front[c]) + 1):
            old_r, old_c = rowmax[r], colmax[c]
            rowmax[r], colmax[c] = max(old_r, v), max(old_c, v)
            # a finished row or column must already reach its tallest stack
            if not ((last_in_row[r] == i and rowmax[r] != side[r]) or (last_in_col[c] == i and colmax[c] != front[c])):
                search(i + 1, total + v)
            rowmax[r], colmax[c] = old_r, old_c
    search(0, 0)
    return best[0]


# my code
top = [[1, 0, 1, 1, 1],
       [1, 1, 0, 1, 1],
       [1, 0, 0, 1, 0],
       [1, 1, 1, 1, 0]]
front = [3, 4, 3, 3, 4]
side = [3, 4, 3, 4]
M = most_cubes(top, front, side)
m = fewest_cubes(top, front, side)
ans = M - m
print(ans)
