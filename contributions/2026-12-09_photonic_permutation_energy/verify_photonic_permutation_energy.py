"""Exact pure-stdlib zero-float verifier for arXiv:2612.10119 (Photonic Permutation Energy)."""
from fractions import Fraction
import hashlib
import json


def permutation_energy_verify(perm: list[int], d_mat: list[list[int]], rho: Fraction) -> dict:
    """Verify H(pi) = P(pi) + B(pi), exact removal score w_r(pi), and sum_r w_r = 2P + B."""
    n = len(perm)
    assert sorted(perm) == list(range(n)) and len(d_mat) == n
    assert Fraction(0) <= rho <= Fraction(1)

    plus_cnt: dict[int, int] = {}
    minus_cnt: dict[int, int] = {}
    for r, c in enumerate(perm):
        plus_cnt[r + c] = plus_cnt.get(r + c, 0) + 1
        minus_cnt[r - c] = minus_cnt.get(r - c, 0) + 1

    p_pi = sum(v * (v - 1) // 2 for v in plus_cnt.values()) + sum(v * (v - 1) // 2 for v in minus_cnt.values())
    b_pi = sum(d_mat[r][perm[r]] for r in range(n))
    h_pi = p_pi + b_pi

    # Exact removal score eq:exact_removal: w_r = n^+_{r+pi(r)} - 1 + n^-_{r-pi(r)} - 1 + D_{r,pi(r)}
    w_list = [
        (plus_cnt[r + perm[r]] - 1) + (minus_cnt[r - perm[r]] - 1) + d_mat[r][perm[r]]
        for r in range(n)
    ]
    w_sum = sum(w_list)
    assert w_sum == 2 * p_pi + b_pi

    # Check proposal normalization sum_{a < b} q_pi(a, b) = 1 whenever W(pi) > 0
    prop_sum_one = False
    if w_sum > 0 and n >= 2:
        q_sum = Fraction(0)
        for a in range(n):
            for b in range(a + 1, n):
                q_ab = (2 * rho) / (n * (n - 1)) + (1 - rho) * Fraction(w_list[a] + w_list[b], (n - 1) * w_sum)
                q_sum += q_ab
        assert q_sum == Fraction(1)
        prop_sum_one = True

    return {
        "n": n,
        "p_pi": p_pi,
        "b_pi": b_pi,
        "h_pi": h_pi,
        "w_sum": w_sum,
        "handshaking_ok": w_sum == 2 * p_pi + b_pi,
        "prop_sum_one": prop_sum_one,
    }


def main() -> None:
    d4 = [[0] * 4 for _ in range(4)]
    # 1. Zero-energy 4-Queens solution [1, 3, 0, 2] -> P(pi) = 0, w_r = 0 for all r
    r1 = permutation_energy_verify([1, 3, 0, 2], d4, Fraction(1, 5))
    # 2. Identity diagonal [0, 1, 2, 3] with nonzero bias matrix -> P(pi) = C(4,2) = 6, W = 12 + B
    d4_bias = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    r2 = permutation_energy_verify([0, 1, 2, 3], d4_bias, Fraction(1, 4))
    # 3. 5-element general permutation with random-free bias matrix
    d5 = [[(i + j) % 3 for j in range(5)] for i in range(5)]
    r3 = permutation_energy_verify([0, 2, 4, 3, 1], d5, Fraction(2, 5))
    assert r1["h_pi"] == 0 and r1["w_sum"] == 0
    assert r2["p_pi"] == 6 and r2["w_sum"] == 16 and r2["prop_sum_one"]
    assert r3["handshaking_ok"] and r3["prop_sum_one"]

    payload = json.dumps({"paper": "2612.10119", "r1": r1, "r2": r2, "r3": r3}, sort_keys=True)
    cert_sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
