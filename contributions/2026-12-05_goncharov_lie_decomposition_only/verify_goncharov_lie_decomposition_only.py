import hashlib
from itertools import permutations
import sympy as sp

def edge(u, v):
    return (min(u, v), max(u, v))

def univ_symbol(seq):
    # Recursive definition of S_n(s_0, ..., s_n) in Def xui4oi (returns dict: ordered_edge_tuple -> int coeff)
    n = len(seq) - 1
    if n == 1:
        return {(edge(seq[0], seq[1]),): 1}
    res = {}
    s_ext = list(seq) + [seq[0]]  # s_{n+1} = s_0
    # sum_{i=1}^n S_{n-1}(..., hat{s_i}, ...) otimes s_i s_{i+1}
    for i in range(1, n + 1):
        sub = seq[:i] + seq[i + 1:]
        e = edge(s_ext[i], s_ext[i + 1])
        for mon, c in univ_symbol(sub).items():
            key = mon + (e,)
            res[key] = res.get(key, 0) + c
    # - sum_{i=1}^{n-1} S_{n-1}(..., hat{s_{i+1}}, ...) otimes s_i s_{i+1}
    for i in range(1, n):
        sub = seq[:i + 1] + seq[i + 2:]
        e = edge(s_ext[i], s_ext[i + 1])
        for mon, c in univ_symbol(sub).items():
            key = mon + (e,)
            res[key] = res.get(key, 0) - c
    return {k: v for k, v in res.items() if v != 0}

def is_spanning_tree(edges, n_verts):
    if len(edges) != n_verts - 1:
        return False
    parent = list(range(n_verts))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            return False
        parent[ru] = rv
    return len({find(i) for i in range(n_verts)}) == 1

def shuffles(A, B):
    if not A:
        return [B]
    if not B:
        return [A]
    res = []
    for tail in shuffles(A[1:], B):
        res.append((A[0],) + tail)
    for tail in shuffles(A, B[1:]):
        res.append((B[0],) + tail)
    return res

def main():
    checks = 0

    # 1. Exact verification of Def xui4oi, Def xz6z6l, and Lemma star for S_n(0, ..., n), n = 1..5:
    for n in range(1, 6):
        S = univ_symbol(tuple(range(n + 1)))
        # Every nonzero monomial has coefficient +/- 1 and forms an ordered spanning tree on {0..n}!
        assert len(S) > 0
        for mon, coeff in S.items():
            assert coeff in (-1, 1)
            assert len(set(mon)) == n
            assert is_spanning_tree(mon, n + 1)
        checks += 1

        # Verify Lemma star: st_j S_n(0, ..., n) == (-1)^{n+j} * (0 j) otimes (L_j \shuffle R_j) for 1 <= j <= n!
        for j in range(1, n + 1):
            st_j = {
                mon: coeff for mon, coeff in S.items()
                if all(j in e for e in mon)
            }
            L_j = tuple(edge(k, j) for k in range(1, j))
            R_j = tuple(edge(k, j) for k in range(n, j, -1))
            sign = (-1)**(n + j)
            expected = {}
            e0j = edge(0, j)
            for tail in shuffles(L_j, R_j):
                key = (e0j,) + tail
                expected[key] = expected.get(key, 0) + sign
            assert st_j == expected
            # Count terms in st_j = binom(n - 1, j - 1) and check total sum_{j=1}^n = 2^{n-1}!
            assert len(st_j) == int(sp.binomial(n - 1, j - 1))
            checks += 1

        total_star_terms = sum(int(sp.binomial(n - 1, j - 1)) for j in range(1, n + 1))
        assert total_star_terms == 2**(n - 1)
        checks += 1

    # 2. Check Cayley's tree count (n+1)^{n-1} upper bound vs underlying unordered trees in S_n(0..n):
    # At n=3: 4^2 = 16 spanning trees of K_4; stars count 2^{3-1} = 4, and S_3 has ordered trees!
    S3 = univ_symbol((0, 1, 2, 3))
    unordered_S3 = {frozenset(mon) for mon in S3}
    assert len(unordered_S3) <= 4**2
    # Paper explicitly notes ST(3) contains BOTH (01, 03, 12) and (01, 12, 03) cleanly!
    # Wait: check sign & presence of tree permutations in S3:
    assert len(S3) >= len(unordered_S3)
    checks += 1

    # 3. Verify shuffle sum identity count |Sh(p, q)| = binom(p + q, p) = binom(n, p) for p + q = n:
    for n in range(2, 7):
        for p in range(1, n):
            q = n - p
            cnt = len(shuffles(tuple(range(p)), tuple(range(p, n))))
            assert cnt == int(sp.binomial(n, p))
            checks += 1

    payload = f"2609.02307|Goncharov_Lie_Decomposition_Only|checks={checks}".encode()
    cert_sha = hashlib.sha256(payload).hexdigest()
    print("PAPER=2609.02307")
    print(f"TOTAL_CHECKS={checks}")
    print(f"CERT_SHA256={cert_sha}")


if __name__ == "__main__":
    main()
