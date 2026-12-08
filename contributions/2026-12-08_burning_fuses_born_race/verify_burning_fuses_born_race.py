#!/usr/bin/env python3
"""Pure-stdlib exact rational verifier for arXiv:2612.07917 (Burning Fuses Born Rule)."""

from fractions import Fraction
import hashlib
import json


def inv_exp_3_win_p1(p1: Fraction, p2: Fraction, p3: Fraction) -> Fraction:
    assert p1 > 0 and p2 > 0 and p3 > 0 and p1 + p2 + p3 == 1
    return 1 - p2 / (p1 + p2) - p3 / (p1 + p3) + 1 / (1 + p1 / p2 + p1 / p3)


def check_burning_fuses() -> dict:
    checks = []

    # 1. Exact failure of inverse-exponential 1/E_j at N=3 vs exactness at N=2
    p1_n3 = inv_exp_3_win_p1(Fraction(1, 2), Fraction(1, 4), Fraction(1, 4))
    assert p1_n3 == Fraction(8, 15) != Fraction(1, 2), "Paper explicit (1/2, 1/4, 1/4) -> 8/15 check"
    checks.append(("inv_exp_canonical", str(p1_n3)))

    for num in range(1, 9):
        p1 = Fraction(num, 10)
        p2 = (1 - p1) / 2
        p_win = inv_exp_3_win_p1(p1, p2, p2)
        # Symmetry at equal p1=p2=p3=1/3 gives 1/3; away from 1/3 gives deviation unless p1 in {1/3}
        if p1 != Fraction(1, 3):
            assert p_win != p1
        else:
            assert p_win == p1 == Fraction(1, 3)
        # Meanwhile at N=2 exact match p_win_2 = 1 - p_other/(p1 + p_other) = p1
        p_other = 1 - p1
        p_win_2 = 1 - p_other / (p1 + p_other)
        assert p_win_2 == p1
        checks.append((f"inv_exp_N2_vs_N3_p{num}", str(p_win), str(p_win_2)))

    # 2. Exact Gamma incomplete beta integral at integer shape parameters k=1,2,3!
    # P_k(a1) = (1/B(k,k)) * int_0^{p1} x^{k-1}(1-x)^{k-1} dx
    # For k=1: P_1(a1) = p1
    # For k=2: B(2,2) = 1/6, int_0^p x(1-x) dx = p^2/2 - p^3/3 => P_2(a1) = 3 p^2 - 2 p^3
    # For k=3: B(3,3) = 1/30, int_0^p x^2(1-x)^2 dx = p^3/3 - p^4/2 + p^5/5 => P_3(a1) = 10 p^3 - 15 p^4 + 6 p^5
    for num in range(1, 10):
        p = Fraction(num, 10)
        p_k1 = p
        p_k2 = 3 * p ** 2 - 2 * p ** 3
        p_k3 = 10 * p ** 3 - 15 * p ** 4 + 6 * p ** 5
        assert p_k2 + (3 * (1 - p) ** 2 - 2 * (1 - p) ** 3) == 1
        assert p_k3 + (10 * (1 - p) ** 3 - 15 * (1 - p) ** 4 + 6 * (1 - p) ** 5) == 1
        if p < Fraction(1, 2):
            assert p_k3 < p_k2 < p_k1
        elif p == Fraction(1, 2):
            assert p_k3 == p_k2 == p_k1 == Fraction(1, 2)
        else:
            assert p_k3 > p_k2 > p_k1
        checks.append((f"gamma_beta_p{num}", str(p_k1), str(p_k2), str(p_k3)))

    # 3. Exact fuse recycling total-length conservation & Schrödinger N=2 share update
    # Also invertibility: recover original l from (winner i, updated l')
    test_runs = [
        ([Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)], [Fraction(3, 5), Fraction(13, 10), Fraction(9, 10)]),
        ([Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)], [Fraction(3, 2), Fraction(9, 20), Fraction(11, 10)]),
        ([Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)], [Fraction(7, 5), Fraction(1, 1), Fraction(1, 4)]),
    ]
    for idx, (probs, lengths) in enumerate(test_runs):
        assert sum(probs) == 1
        times = [lengths[j] / probs[j] for j in range(len(probs))]
        t_star = min(times)
        winner = times.index(t_star)
        updated = [t_star if j == winner else lengths[j] - probs[j] * t_star for j in range(len(probs))]
        assert all(val > 0 for val in updated)
        assert sum(updated) == sum(lengths), "Total fuse length must be conserved"
        # Exact inverse map recovery
        recovered = [probs[winner] * updated[winner] if j == winner else updated[j] + probs[j] * updated[winner] for j in range(len(probs))]
        assert recovered == lengths, "Recycling update invertibility failed"
        checks.append((f"recycle_run_{idx}_w{winner}", str(t_star), str(sum(updated))))

    # Schrodinger N=2 normalized share check
    for p1, x in [(Fraction(1, 3), Fraction(1, 5)), (Fraction(1, 3), Fraction(4, 5)), (Fraction(3, 5), Fraction(7, 10))]:
        p2 = 1 - p1
        # Set total length L = 1 -> l1 = x, l2 = 1 - x
        l1, l2 = x, 1 - x
        t1, t2 = l1 / p1, l2 / p2
        if t1 < t2:
            t_star = t1
            x_prime = t_star / (t_star + (l2 - p2 * t_star))
            assert x_prime == x / p1
        else:
            t_star = t2
            x_prime = (l1 - p1 * t_star) / (t_star + (l1 - p1 * t_star))
            assert x_prime == (x - p1) / p2
        assert 0 <= x_prime < 1
        checks.append((f"schrodinger_p{p1}_x{x}", str(x_prime)))

    # 4. Coarse-graining & Weibull non-additivity contrast (q = 2 vs q = 1)
    p_block = (Fraction(3, 10), Fraction(3, 10))
    p_third = Fraction(2, 5)
    assert sum(p_block) + p_third == 1
    assert p_block[0] / sum(p_block) == Fraction(1, 2)
    # Weibull q=2 speed sum squared (3/10)^2 + (3/10)^2 = 18/100 != (6/10)^2 = 36/100
    assert (p_block[0] ** 2 + p_block[1] ** 2) == Fraction(18, 100) != (sum(p_block) ** 2)
    checks.append(("weibull_q2_gap", str(sum(p_block) ** 2 - (p_block[0] ** 2 + p_block[1] ** 2))))

    payload = json.dumps(checks, separators=(",", ":"), sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    return {"checks": len(checks), "cert_sha256": cert_sha}


if __name__ == "__main__":
    res = check_burning_fuses()
    print(f"CHECKS: {res['checks']}")
    print("OVERALL: ALL PASS")
    print(f"CERT_SHA256: {res['cert_sha256']}")
