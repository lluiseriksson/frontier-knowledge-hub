import hashlib
import json
from math import gcd, lcm


def verify_hosszu_gluskin_total_associativity():
    """Verify exact inner-periodic Hosszú-Gluskin n-ary associativity over GL_2(Z/pZ) rings."""
    checks = 0
    for p, m in [(5, 3), (7, 4), (11, 3)]:
        # Wait: matrix M_2(Z/pZ), choose invertible g, define sigma(X) = g X g^{-1} mod p, c = g^m mod p!
        def mmul(A, B):
            return [
                [(A[0][0] * B[0][0] + A[0][1] * B[1][0]) % p, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % p],
                [(A[1][0] * B[0][0] + A[1][1] * B[1][0]) % p, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % p],
            ]

        def minv(A):
            det = (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % p
            dinv = pow(det, p - 2, p)
            return [[(A[1][1] * dinv) % p, (-A[0][1] * dinv) % p], [(-A[1][0] * dinv) % p, (A[0][0] * dinv) % p]]

        g = [[1, 1], [0, 2]] if p != 2 else [[1, 1], [1, 0]]
        ginv = minv(g)

        def sigma(X):
            return mmul(mmul(g, X), ginv)

        def sigma_pow(X, k):
            res = X
            for _ in range(k):
                res = sigma(res)
            return res

        c = [[1, 0], [0, 1]]
        for _ in range(m):
            c = mmul(c, g)
        # Verify datum compatibility: sigma(c) == c and sigma^m(X) == c X c^{-1}
        assert sigma(c) == c
        cinv = minv(c)
        mats = [
            [[1, 2], [3, 1]],
            [[2, 1], [0, 3]],
            [[1, 0], [4, 2]],
            [[3, 2], [1, 4]],
            [[0, 1], [p - 1, 2]],
        ]
        for X in mats:
            assert sigma_pow(X, m) == mmul(mmul(c, X), cinv)
            checks += 1

        def bracket(*args):
            assert len(args) == m + 1
            acc = args[0]
            for idx in range(1, m):
                acc = mmul(acc, sigma_pow(args[idx], idx))
            acc = mmul(acc, mmul(c, args[m]))
            return acc

        # Check all n-ary total associativity positions: [a_0,...,a_{i-1}, [a_i,...,a_{i+m}], ..., a_{2m}]
        # equals identical flattened evaluation independent of cut position i in 0..m!
        seq = [mats[k % len(mats)] for k in range(2 * m + 1)]
        evals = []
        for pos in range(m + 1):
            inner = bracket(*seq[pos : pos + m + 1])
            outer_args = seq[:pos] + [inner] + seq[pos + m + 1 :]
            evals.append(bracket(*outer_args))
        for val in evals[1:]:
            assert val == evals[0]
            checks += 1
    return checks


def verify_diagonal_orbit_stabilizer_law():
    """Verify exact (X x X)/C_m orbit count gcd(la, lb), size lcm(la, lb), and d_X = gcd(l_alpha)."""
    checks = 0
    # Test finite C_m-sets X = disjoint union of transitive C_m/H_alpha orbits with index l_alpha | m
    configs = [
        (6, [2, 3]),
        (12, [4, 6, 3]),
        (12, [12]),          # regular C_{12}
        (10, [5, 2, 10]),
        (8, [4, 4, 2]),
    ]
    for m, lengths in configs:
        # Elements of X represented as (orbit_idx, pos_mod_l) with C_m generator adding +1 mod l_alpha
        pts = [(idx, x) for idx, ell in enumerate(lengths) for x in range(ell)]
        seen = set()
        orbits = []
        for p in pts:
            for q in pts:
                if (p, q) in seen:
                    continue
                orb = []
                cur_p, cur_q = p, q
                while (cur_p, cur_q) not in seen:
                    seen.add((cur_p, cur_q))
                    orb.append((cur_p, cur_q))
                    cur_p = (cur_p[0], (cur_p[1] + 1) % lengths[cur_p[0]])
                    cur_q = (cur_q[0], (cur_q[1] + 1) % lengths[cur_q[0]])
                orbits.append(orb)
        # Verify sum(|O|) == |X|^2 and every orbit pair (alpha, beta) matches eq:intro-orbit
        assert sum(len(o) for o in orbits) == len(pts) ** 2
        for a, la in enumerate(lengths):
            for b, lb in enumerate(lengths):
                pair_orbs = [o for o in orbits if o[0][0][0] == a and o[0][1][0] == b]
                assert len(pair_orbs) == gcd(la, lb)
                expected_len = lcm(la, lb)
                expected_stab = m // expected_len
                for o in pair_orbs:
                    assert len(o) == expected_len
                    assert m // len(o) == expected_stab
                    checks += 1
        # Verify d_X = gcd{|O|} == gcd_alpha(l_alpha) (eq:intro-dx)
        d_orb = 0
        for o in orbits:
            d_orb = gcd(d_orb, len(o))
        d_lat = 0
        for la in lengths:
            d_lat = gcd(d_lat, la)
        assert d_orb == d_lat
        checks += 2
    return checks


def main():
    c1 = verify_hosszu_gluskin_total_associativity()
    c2 = verify_diagonal_orbit_stabilizer_law()
    total = c1 + c2
    payload = {"cycle": 961, "arxiv": "2512.11102", "checks": total, "hg": c1, "orbits": c2}
    cert_sha = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS_PASSED: {total}")
    print(f"CERT_SHA256: {cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
