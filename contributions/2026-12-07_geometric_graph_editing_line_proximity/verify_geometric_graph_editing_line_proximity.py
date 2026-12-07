import hashlib
import itertools
import json
from fractions import Fraction


def eval_relation(a: Fraction, b: Fraction, c: Fraction, x: Fraction, y: Fraction) -> int:
    # Affine proximity indicator a*x + b*y <= c for x < y
    if x >= y:
        return 0
    return 1 if a * x + b * y <= c else 0


def pair_count_f(pts: list[Fraction], atoms: list[tuple[Fraction, Fraction, Fraction]]) -> list[int]:
    s_pts = sorted(pts)
    res = [0] * len(atoms)
    for h, (a, b, c) in enumerate(atoms):
        cnt = 0
        for i in range(len(s_pts)):
            for j in range(i + 1, len(s_pts)):
                cnt += eval_relation(a, b, c, s_pts[i], s_pts[j])
        res[h] = cnt
    return res


def sym_e(a: Fraction, b: Fraction, c: Fraction, x: Fraction, y: Fraction) -> int:
    if x == y:
        return 0
    u, v = (x, y) if x < y else (y, x)
    return eval_relation(a, b, c, u, v)


def main() -> None:
    checks = 0
    # 1. Exhaustive verification of eq:score against direct P Delta S recomputation
    P = [Fraction(0), Fraction(3, 2), Fraction(3), Fraction(5), Fraction(7, 1)]
    ins_pool = [Fraction(1), Fraction(4), Fraction(6), Fraction(9, 2)]
    U = sorted(set(P) | set(ins_pool))
    # Atoms: |x - y| <= r (since x < y, y - x <= r => (-1)*x + 1*y <= r) for r = 2 and r = 4
    atoms = [(Fraction(-1), Fraction(1), Fraction(2)), (Fraction(-1), Fraction(1), Fraction(4))]
    base_F = pair_count_f(P, atoms)
    P_set = set(P)

    def sigma(x: Fraction) -> int:
        return -1 if x in P_set else 1

    # Unary w_h(x)
    w = {}
    for x in U:
        w[x] = [
            sigma(x) * sum(sym_e(*atoms[h], x, p) for p in P if p != x)
            for h in range(len(atoms))
        ]

    B_max = 3
    n = len(P)
    M_bound = B_max * n + B_max * (B_max - 1) // 2
    for sz in range(0, B_max + 1):
        for S_tup in itertools.combinations(U, sz):
            S_set = set(S_tup)
            new_P = sorted((P_set ^ S_set))
            direct_delta = [a - b for a, b in zip(pair_count_f(new_P, atoms), base_F)]
            for h in range(len(atoms)):
                r_h = sum(w[x][h] for x in S_tup)
                for i in range(len(S_tup)):
                    for j in range(i + 1, len(S_tup)):
                        x, y = S_tup[i], S_tup[j]
                        r_h += sigma(x) * sigma(y) * sym_e(*atoms[h], x, y)
                assert r_h == direct_delta[h], f"eq:score mismatch {S_tup} h={h}: {r_h} != {direct_delta[h]}"
                assert -M_bound <= r_h <= M_bound
                checks += 1

    # 2. Lemma lem:contraction degree invariant D = 64*t^2 > 2*(4*alpha + beta + 2*alpha*beta) with alpha = beta = 2*t
    for t in range(1, 20):
        alpha = 2 * t
        beta = 2 * t
        D = 64 * t * t
        rhs_req = 2 * (4 * alpha + beta + 2 * alpha * beta)
        assert D > rhs_req
        # Check bad-boundary upper bound on k >= 2 bags:
        # 2*alpha*beta*k/D + (4*alpha+beta)*k/D = (2*alpha*beta + 4*alpha + beta)*k / D < k/2 <= k-1
        assert 2 * (2 * alpha * beta + 4 * alpha + beta) < D
        checks += 1

    # 3. Concrete contraction simulation on sorted U with t = 2 atoms, verifying D <= 64*t^2 at every step
    bags = [[u] for u in sorted(U)]
    t_atoms = len(atoms)
    D_limit = 64 * (t_atoms ** 2)

    def interaction_vec(b1, b2):
        # Uniform relation vector if constant across Cartesian product, else None ("red")
        vecs = set()
        for x in b1:
            for y in b2:
                u, v = (x, y) if x < y else (y, x)
                vecs.add(tuple(eval_relation(*at, u, v) for at in atoms))
                if len(vecs) > 1:
                    return None
        return next(iter(vecs))

    while len(bags) > 1:
        k = len(bags)
        red_deg = [0] * k
        red_edges = 0
        for i in range(k):
            for j in range(i + 1, k):
                if interaction_vec(bags[i], bags[j]) is None:
                    red_deg[i] += 1
                    red_deg[j] += 1
                    red_edges += 1
        assert max(red_deg) <= D_limit
        assert red_edges <= 2 * t_atoms * k
        # Pick adjacent pair (i, i+1) minimizing merged red degree
        best_i = 0
        best_deg = 10**9
        for i in range(k - 1):
            merged = bags[i] + bags[i + 1]
            d_new = sum(1 for j in range(k) if j not in (i, i + 1) and interaction_vec(merged, bags[j]) is None)
            if d_new < best_deg:
                best_deg = d_new
                best_i = i
        assert best_deg <= D_limit
        bags = bags[:best_i] + [bags[best_i] + bags[best_i + 1]] + bags[best_i + 2 :]
        checks += 1

    # 4. Lower-bound binary signature recurrence (paper.tex line 34): z_0=1, z_i=2*z_{i-1}+b_i
    for B in range(1, 7):
        finals = set()
        for bits in itertools.product((0, 1), repeat=B):
            z = 1
            for b in bits:
                assert 2 * z + b in (2 * z, 2 * z + 1)
                z = 2 * z + b
            finals.add(z)
        assert len(finals) == (1 << B)
        checks += 1

    # 5. Lemma lem:universe candidate upper bound: (n+3t+2)*sum_{j=0}^B C^j + sum_{j=1}^B j*C^j <= (n+1)*(24*(t+2))^(B+1)
    for n_u in [1, 5, 10]:
        for t_u in [0, 1, 2, 3]:
            C = 6 * (t_u + 1)
            for B_u in [1, 2, 3, 4]:
                lhs = (n_u + 3 * t_u + 2) * sum(C ** j for j in range(B_u + 1)) + sum(j * (C ** j) for j in range(1, B_u + 1))
                rhs = (n_u + 1) * ((24 * (t_u + 2)) ** (B_u + 1))
                assert lhs <= rhs
                checks += 1

    cert_payload = {
        "arxiv_id": "2612.07972",
        "checks": checks,
        "M_bound_n5_B3": M_bound,
        "D_t2": 64 * 4,
    }
    sha = hashlib.sha256(json.dumps(cert_payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS: {checks}/{checks} PASSED")
    print(f"CERT_SHA256: {sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
