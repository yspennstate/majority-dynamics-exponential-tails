"""Finite checks accompanying Exponential tails for clusters and fixation.

Requires only the Python 3 standard library. The finite checks do not prove the
infinite-lattice estimates. They test the local implications used in the proof.
"""
from itertools import product
from math import comb
from fractions import Fraction

# Center 0, cardinal neighbors 1 to 4 in cyclic order, then the four corners.
# Corner 5+i completes the square spanned by neighbors 1+i and 1+(i+1)%4.
CENTER = 0
SIDES = range(1, 5)
SQUARES = tuple((0, i+1, i+5, 1+(i+1) % 4) for i in range(4))
PERIMETERS = {tuple(sorted((u, v))) for sq in SQUARES
              for u, v in zip(sq, sq[1:]+sq[:1])}


def require(test, message, *args):
    if not test:
        raise AssertionError((message, *args))


def alternating(bits, square):
    a, b, c, d = square
    return bits[a] == bits[c] != bits[b] == bits[d]


def diagonals(bits, square):
    # Before a flip, an alternating incident square has had no earlier flip.
    # If this is its first flip, the two neighbors of the center are joined.
    a, b, c, d = square
    if alternating(bits, square):
        return [(b, d)]
    # Over-approximate the possible previously decided diagonals.
    return [None, (a, c), (b, d)]


def check_connection(bits, edges, color):
    incident = {v if u == 0 else u for u, v in edges if u == 0 or v == 0}
    targets = {v for v in incident if bits[v] == color}
    if len(targets) < 2:
        return
    seen = {min(targets)}
    while True:
        prev = set(seen)
        for u, v in edges:
            if 0 not in (u, v) and bits[u] == bits[v] == color:
                if u in seen or v in seen:
                    seen.update((u, v))
        if prev == seen:
            break
    require(targets <= seen, "failure of rerouting", bits, edges, targets)


def check_patches():
    changed = graphs = 0
    for bits in product((0, 1), repeat=9):
        disagree = sum(bits[v] != bits[0] for v in SIDES)
        if disagree < 3:
            continue
        changed += 1
        replacement = (1 - bits[0],) + bits[1:]
        require(2*disagree - 4 >= 2, "energy drop")
        for sq in SQUARES:
            require(not alternating(replacement, sq), "new alternating square", bits)
        for chosen in product(*(diagonals(bits, sq) for sq in SQUARES)):
            edges = PERIMETERS.union(edge for edge in chosen if edge)
            for c in (0, 1):
                check_connection(bits, edges, c)
            graphs += 1
    require(changed == 2*(comb(4, 3)+1)*16, "flip count")
    return changed, graphs


def check_updates():
    separations = comparable = 0
    for x in product((0, 1), repeat=5):
        for y in product((0, 1), repeat=5):
            first = sum(x) >= 3
            second = sum(y) >= 3
            if all(a <= b for a, b in zip(x, y)):
                comparable += 1
                require(first <= second, "attractiveness", x, y)
            if first and not second:
                separations += 1
                indices = {i for i in range(5) if x[i] and not y[i]}
                require(indices, "no earlier discrepant input")
                if x[0] == 0:
                    require(0 not in indices and sum(x[1:]) >= 3,
                            "label not inherited from a supporting neighbor")
    require((separations, comparable) == (256, 243), "update counts")
    return separations, comparable


def check_plaquette_histories():
    # Product order on two spins at each corner. Starting at a common
    # alternating state, the first flip below that adds the one diagonal
    # forces that square above to be nonalternating by then. Enumerate
    # the ordered states before and after that single update.
    states = [(0, 0), (0, 1), (1, 1)]
    checked = 0
    for A in product(states, repeat=4):
        for B in product(states, repeat=4):
            if sum(a != b for a, b in zip(A, B)) != 1:
                continue
            low0, high0 = zip(*A)
            low1, high1 = zip(*B)
            if low0 == (1, 0, 1, 0) and low1 != low0:
                # Condition on the lower square's first flip adding its
                # one diagonal. The upper one endpoints cannot have moved.
                if sum(low1) == 3:
                    require(high1[0] and high1[2] and sum(high1) >= 3,
                            "upper witness at first lower flip")
                    checked += 1
    require(checked > 0, "vacuous diagonal check")
    return checked


def check_protected_rows():
    """Test both small end cases and longer rows at every possible front."""
    def neighbors(x, y):
        return {(x+1,y), (x-1,y), (x,y+1), (x,y-1)}
    cases = 0
    for n in range(1, 65):
        support = set(product((-2,-1), (0,1)))
        wall = set(product(range(n+1), (-1,1)))
        wall |= set(product((0,1), (-2,2))) | {(n,0)}
        active = set(product(range(n), (0,)))
        require(len(wall) == 2*n+7 and len(support | active) == n+4, "pattern count")
        require(not wall & (support | active), "disjoint spins")
        for stable in (wall, support):
            require(all(len(neighbors(*x) & stable) >= 2 for x in stable),
                    "unstable support", n)
        for k in range(n-1, -1, -1):
            unstable = {x for x in active if len(neighbors(*x) & wall) >= 3}
            require(unstable == {(k,0)}, "bad front", n, k)
            others = active - unstable
            require(all(len(neighbors(*x) & (active | support)) >= 2 for x in others),
                    "unspecified exterior matters", n, k)
            active.remove((k,0))
            require(len(neighbors(k,0) & wall) >= 2, "unstable new zero", n, k)
            wall.add((k,0))
            cases += 1
    return cases


def check_missing_diagonal():
    """An alternating square must use the indicated diagonal."""
    bits = (0,0,1,1,1,0,0,0,0)
    try:
        check_connection(bits, PERIMETERS, 1)
    except AssertionError:
        return
    raise AssertionError("deliberately omitted diagonal went undetected")


def check_constants():
    # Disjointness of closed boxes at distance 13r and all small-size
    # integer covers in the exploration. The formulas scale linearly.
    for r in range(2, 101):
        require(13*r > 2*6*r, "overlapping independent boxes")
        require(8*r + 2 <= 10*r and 4*r+1 <= 6*r, "box margins")
    rho = Fraction(1, 128**169)
    require(64**169 * rho == Fraction(1, 2)**169, "animal base")
    require(4 * 8**2 == 256, "late flip count")
    # 30 strips, each starting 4h later, close a period 120h with overlap h.
    require(30*4 == 120 and 5-4 == 1, "strip closure")


if __name__ == "__main__":
    c, d = check_patches()
    print("Flipping spin patches:", c)
    print("Admissible local graph tests (including a superset of histories):", d)
    s, o = check_updates()
    print("Separated outputs and comparable input pairs:", s, o)
    print("Upper endpoint checks:", check_plaquette_histories())
    check_missing_diagonal()
    print("Negative control caught a missing diagonal.")
    print("Protected-row front checks:", check_protected_rows())
    check_constants()
    print("Finite checks passed.")
