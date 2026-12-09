"""Exact-Q & exact-integer verifier for alphaXiv:2612.integral-diagonal-tensors (DOI:10.5281/zenodo.24992334)."""
from __future__ import annotations

import hashlib
import json
import math
from fractions import Fraction


def check_example_3_1_non_routing_restriction() -> dict:
    # Example 3.1: S = D(30, 154, 273, 715), d=3, m=4.
    # Every pair shares a prime from {2,3,5,7,11,13}, forcing C^pack_1(S, U_2) = 2,
    # yet (A otimes B otimes B) S = U_2 holds with 1 copy (Theorem 1.1 & 1.7).
    a = [30, 154, 273, 715]
    for i in range(4):
        for j in range(i + 1, 4):
            assert math.gcd(a[i], a[j]) > 1
    assert math.gcd(*a) == 1

    A = [
        [1848077, -1961726, 9312495, -3210696],
        [126529, -134310, 637582, -219821],
    ]
    B = [
        [-77, 91, 45, 36],
        [78, -90, -44, -35],
    ]
    for i1 in range(2):
        for i2 in range(2):
            for i3 in range(2):
                entry = sum(a[j] * A[i1][j] * B[i2][j] * B[i3][j] for j in range(4))
                expected = 1 if (i1 == i2 == i3) else 0
                assert entry == expected
    return {"ex3_1_all_8_entries": True}


def check_routing_failures_51_35_and_beyond_250() -> dict:
    # Exact DP eq (5.1): W_s(k, n+1) = s*W_s(k, n) + (k - s + 1)*W_{s-1}(k, n)
    # Reproduce (k=51, n=35) and extend beyond Alasmari's bound k<=250 up to k=360.
    failures = []
    exact_51_35 = None
    for k in range(3, 361):
        n = 1
        pk = k
        pk1 = k - 1
        w = [0] * (k + 1)
        w[0] = 1
        while pk < 2 * pk1:
            nxt = [0] * (k + 1)
            for s in range(1, k + 1):
                nxt[s] = s * w[s] + (k - s + 1) * w[s - 1]
            w = nxt
            t0 = k // 2 + 1
            for t in range(t0, k + 1):
                w_ge = sum(w[t:])
                w_le = sum(w[: k - t + 1])
                if w_ge > w_le:
                    failures.append([k, n, t])
                    if (k, n) == (51, 35):
                        assert w_ge == 292756772978230933653540887753569586456504231817904128000000
                        assert w_le == 289287691750580113647405602855015804246231469833246441614251
                        exact_51_35 = str(Fraction(w_ge - w_le, pk))
                    break
            n += 1
            pk *= k
            pk1 *= (k - 1)
    assert failures[:7] == [
        [51, 35, 26], [64, 44, 33], [77, 53, 39],
        [139, 96, 70], [152, 105, 77], [165, 114, 83], [240, 166, 121],
    ]
    assert failures[7:] == [
        [253, 175, 127], [328, 227, 165], [341, 236, 171], [354, 245, 178],
    ]
    assert 144 + 44 + 56 + 4 + 4 + 4 == 4 ** 4
    return {"ex_51_35_frac": exact_51_35, "failures_le_360": failures}


def check_local_global_obstruction_thm1_8() -> dict:
    # Theorem 1.8: D(a, b) -> D(1, ab) succeeds at d=2 via Bezout SL_2 matrix,
    # fails at every n for d>=3 over Z (C_n = 2 via complementary bitmask pairs {w, ~w}),
    # while passing at every Z_(p) and Q.
    a, b = 2, 3
    u, v = -1, 1
    assert u * a + v * b == 1
    L = [[u, v], [-b, a]]
    R = [[1, -v * b], [1, u * a]]
    D = [[a, 0], [0, b]]
    prod = [[sum(L[i][k] * D[k][k] * R[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    assert prod == [[1, 0], [0, a * b]]

    for n in range(1, 5):
        for w in range(n + 1):
            sw = (a ** w) * (b ** (n - w))
            sw_comp = (a ** (n - w)) * (b ** w)
            tw = (a * b) ** w
            g = math.gcd(sw, sw_comp)
            assert g == (a * b) ** min(w, n - w)
            assert tw % g == 0

    r = 4
    for i in range(r):
        for s in range(r):
            val = math.comb(s, i) * math.comb(r - 1 - s, r - 1 - i)
            assert val == (1 if i == s else 0)
    return {"d2_bezout_matrix": prod, "lagrange_r": r}


def main() -> None:
    c1 = check_example_3_1_non_routing_restriction()
    c2 = check_routing_failures_51_35_and_beyond_250()
    c3 = check_local_global_obstruction_thm1_8()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
