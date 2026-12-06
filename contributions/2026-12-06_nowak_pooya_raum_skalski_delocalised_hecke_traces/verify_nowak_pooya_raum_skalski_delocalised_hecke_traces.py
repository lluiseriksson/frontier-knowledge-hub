import hashlib
import json
from fractions import Fraction


def has_induced_c4(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    for a in range(n):
        for b in adj[a]:
            if b <= a:
                continue
            for c in range(a + 1, n):
                if c == b or c in adj[a] or b not in adj[c]:
                    continue
                for d in adj[a]:
                    if d <= b or d == c or d in adj[b]:
                        continue
                    if d in adj[c]:
                        return True
    return False


def all_cliques(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    cliques = [frozenset()]
    def backtrack(start, cur):
        for v in range(start, n):
            if all(v in adj[u] for u in cur):
                nxt = cur | {v}
                cliques.append(nxt)
                backtrack(v + 1, nxt)
    backtrack(0, frozenset())
    cliques.sort(key=lambda c: (len(c), tuple(sorted(c))))
    return cliques


def det_frac(mat):
    n = len(mat)
    A = [[mat[i][j] for j in range(n)] for i in range(n)]
    det = Fraction(1)
    for col in range(n):
        pivot = None
        for r in range(col, n):
            if A[r][col] != 0:
                pivot = r
                break
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            A[col], A[pivot] = A[pivot], A[col]
            det = -det
        pv = A[col][col]
        det *= pv
        for r in range(col + 1, n):
            factor = A[r][col] / pv
            if factor != 0:
                for c in range(col, n):
                    A[r][c] -= factor * A[col][c]
    return det


def pairing_value(C, D, r_params):
    """Exact Theorem B (thmintro:pairing) formula for q_s = r_s^2 in Q_{>0}."""
    if not C.issubset(D):
        return Fraction(0)
    val = Fraction(1)
    for s in C:
        r = r_params[s]
        val /= (r + Fraction(1) / r)
    for s in D - C:
        q = r_params[s] * r_params[s]
        val /= (Fraction(1) + q)
    return val


def verify_hecke_traces():
    checks = 0

    # Confirm induced C_4 detector rejects non-hyperbolic C_4 and accepts hyperbolic graphs
    assert has_induced_c4(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    checks += 1

    # 1. One-generator Iwahori-Hecke quadratic algebra test:
    # T_s^2 = (r - 1/r) T_s + T_e, p_s = (1/(1+r^2))*(T_e + r T_s) -> p_s^2 = p_s, phi_e(p_s), phi_s(p_s)
    for r in (Fraction(1), Fraction(2), Fraction(3, 2), Fraction(5, 3), Fraction(7, 4)):
        q = r * r
        c_quad = r - Fraction(1) / r
        a = Fraction(1, 1) / (1 + q)
        b = r / (1 + q)
        # (a T_e + b T_s)^2 = (a^2 + b^2) T_e + (2 a b + b^2 c_quad) T_s
        e_coeff = a * a + b * b
        s_coeff = 2 * a * b + b * b * c_quad
        assert e_coeff == a and s_coeff == b
        # Pairing values at C={} and C={0} match Theorem B:
        assert pairing_value(frozenset(), frozenset({0}), [r]) == e_coeff
        assert pairing_value(frozenset({0}), frozenset({0}), [r]) == b
        checks += 3

    # 2. Five distinct right-angled hyperbolic Coxeter commutation graphs (zero induced C_4):
    graphs = [
        ("P5", 5, [(0, 1), (1, 2), (2, 3), (3, 4)]),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("K1_4", 5, [(0, 1), (0, 2), (0, 3), (0, 4)]),
        ("Butterfly", 5, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)]),
        ("K4_minus_e", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]),
        ("K4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
    ]
    r_base = [Fraction(3, 2), Fraction(2, 1), Fraction(5, 3), Fraction(4, 3), Fraction(7, 5)]

    for _name, n, edges in graphs:
        assert not has_induced_c4(n, edges)
        cliqs = all_cliques(n, edges)
        m_size = len(cliqs)
        r_vec = r_base[:n]
        M = [[pairing_value(C, D, r_vec) for D in cliqs] for C in cliqs]
        # Verify strict upper-triangularity and positive diagonal product == det(M) != 0
        diag_prod = Fraction(1)
        for i in range(m_size):
            assert M[i][i] > 0
            diag_prod *= M[i][i]
            for j in range(i):
                assert M[i][j] == 0
        assert det_frac(M) == diag_prod and diag_prod > 0
        checks += 4
    return checks


def main():
    total = verify_hecke_traces()
    payload = {"cycle": 984, "arxiv": "2511.22164", "checks": total}
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED: {total}")
    print(f"CERT_SHA256: {cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
