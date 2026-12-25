"""Check the cycle constructions using only integer arithmetic."""
from collections import Counter


def verify(s, n, k, cycles):
    labels = [u for cycle in cycles for u in cycle]
    assert len(labels) == len(set(labels)) == 3*s
    assert n < min(labels) and max(labels) <= n+k
    internal = [(u, v) for cycle in cycles
                for u, v in zip(cycle, cycle[1:] + cycle[:1])]
    assert len(internal) == 3*s

    def weights(arcs):
        result = [0] * (n+k+1)
        for u, v in arcs:
            result[u] -= v
            result[v] += u
        return result

    w = weights(internal)
    cross = []
    nodes = Counter()
    for u in range(n+1, n+k+1):
        if w[u]:
            a = abs(w[u])
            assert 1 <= a <= n
            nodes[a] += 1
            cross.append((u, a) if w[u] > 0 else (a, u))
    assert len(nodes) == s and set(nodes.values()) == {3}
    joined = internal + cross
    assert len({tuple(sorted(e)) for e in joined}) == len(joined)
    assert all(u != v for u, v in joined)
    assert not any(weights(joined))


def triple(a, b, x, y):
    z, c = x+y, a+b+x
    return [(a, a+x, a+z), (b, c+y, b+x, c, b+z, c+z)]


def construct(s):
    if s == 3:
        return 3, 13, triple(4, 8, 1, 2)
    if s == 6:
        return 13, 48, triple(14, 28, 6, 7) + triple(15, 29, 2, 8)
    even = (s % 2 == 0)
    q = s-3 if even else s
    m = (q-1)//2
    n = 4*m + int(even)
    while (n-2*m) % 3 != 1:
        n += 1
    t = pow(4, -1, q)
    p = [i if i % 2 == 0 else n-i//2 for i in range(q)]
    d = [p[(i+1) % q]-p[i] for i in range(q)]
    assert len(set(map(abs, d))) == q and sum(d) == 0
    assert len({p[i]+p[(i+m) % q] for i in range(q)}) == q
    b = n + (8 if even else 1)
    A = 4*n + (8 if even else 1)
    U = [A-p[(i+1-t) % q]-p[(i+t) % q] for i in range(q)]
    V = [b+p[(i+t) % q] for i in range(q)]
    C = [A+b-p[(i+1) % q] for i in range(q)]
    cycles = [[U[i*t % q] for i in range(q)],
              [v for pair in zip(V, C) for v in pair]]
    if even:
        assert min(map(abs, d)) > 3
        cycles.extend(triple(n+4, A+4, 1, 2))
    k = 4*n + (20 if even else 2)
    assert k <= 8*s + (0 if even else 2)
    return n, k, cycles


def main():
    if not __debug__:
        raise RuntimeError("Run without Python optimization flags")
    counts = Counter()
    for s in [3] + list(range(5, 501)):
        n, k, cycles = construct(s)
        for order in (k, k+7):
            verify(s, n, order, cycles)
            counts["direct"] += 1
    for r in range(1, 101):
        A, B = 15*r-14, 16*r-15
        scaled = [tuple(d*v for v in cycle) for d in range(A, B+1)
                  for cycle in triple(4, 8, 1, 2)]
        for n in sorted({3*B, 4*A-1}):
            for extra in (0, 7):
                verify(3*r, n, 16*B-n+extra, scaled)
                counts["dilations"] += 1
    print("All joined weights vanish.")
    print("Direct examples:", counts["direct"])
    print("Dilation examples:", counts["dilations"])


if __name__ == "__main__":
    main()
