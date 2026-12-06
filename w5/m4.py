'''
Math:
We can use the toolkit to do the bulk of the coding, then we put in the relevant road closures. We know some roadblocks will
not be hit as they are not on the rectangle of start to P and P to end
'''

# ---- COMB.PATH.streets ----
def street(p, q):
    """A street between two neighbouring corners, written west->east or south->north."""
    return (min(p, q), max(p, q))

def routes(a, b, closed=()):
    """Number of routes from corner a to corner b going only east (x + 1) or north (y + 1),
    using no street in closed (pairs of neighbouring corners, any order)."""
    closed = {street(p, q) for p, q in closed}
    (x0, y0), (x1, y1) = a, b
    if x1 < x0 or y1 < y0:
        return 0
    N = {}
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            if (x, y) == a:
                N[a] = 1
                continue
            v = 0
            if x > x0 and street((x - 1, y), (x, y)) not in closed: v += N[(x - 1, y)]
            if y > y0 and street((x, y - 1), (x, y)) not in closed: v += N[(x, y - 1)]
            N[(x, y)] = v
    return N[b]

def routes_through(a, p, b, closed=()):
    """Routes from a to b that pass the corner p."""
    return routes(a, p, closed) * routes(p, b, closed)

#my code below:
ans = routes_through((0, 0), (3, 2), (7, 5), closed=[((0,2), (1,2)), ((1, 0), (2, 0)), ((2, 1), (2, 2)), ((5, 2), (6, 2)), ((4, 3), (4,4)), ((3,4),(4,4)), ((5,4),(5,5)), ((6, 4), (7, 4))])
print(ans)