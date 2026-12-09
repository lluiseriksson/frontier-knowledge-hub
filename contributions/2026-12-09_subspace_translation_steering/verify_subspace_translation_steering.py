"""Exact-Q verifier for arXiv:2612.10652 (Subspace translation optimality & steering variance)."""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction


def check_optimal_centroid_translation() -> dict:
    # Optimal b* = (1/N) sum (h_t_i - h_m_i) = mu_t - mu_m minimizes D(b) = sum ||h_m_i + b - h_t_i||^2
    hm = [Fraction(1), Fraction(3), Fraction(2), Fraction(6)]
    ht = [Fraction(4), Fraction(5), Fraction(5), Fraction(10)]
    mu_m = Fraction(sum(hm), len(hm))
    mu_t = Fraction(sum(ht), len(ht))
    b_star = mu_t - mu_m

    def loss(b: Fraction) -> Fraction:
        return sum((m + b - t) ** 2 for m, t in zip(hm, ht))

    d_star = loss(b_star)
    # Exact orthogonal decomposition: loss(b) = d_star + N * (b - b_star)^2
    for b_alt in [Fraction(0), Fraction(1), b_star - Fraction(1, 2), b_star + Fraction(2)]:
        diff = loss(b_alt) - d_star
        assert diff == len(hm) * (b_alt - b_star) ** 2
        assert loss(b_alt) >= d_star
    return {"b_star": str(b_star), "min_loss": str(d_star)}


def check_linear_vs_translation_residual() -> dict:
    # Linear steering: b + (A - I) z; reduces to translation b when A = I
    b = Fraction(3, 2)
    z = [Fraction(2), Fraction(-1)]
    a_id = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    shift_id = [b + sum((a_id[i][j] - (1 if i == j else 0)) * z[j] for j in range(2)) for i in range(2)]
    assert shift_id == [b, b]
    return {"reduces_to_b": True}


def check_interpolation_strength_scale() -> dict:
    h0 = Fraction(4)
    b_star = Fraction(3)
    taus = [Fraction(0), Fraction(1, 2), Fraction(1)]
    hs = [h0 + t * b_star for t in taus]
    assert hs[0] == h0 and hs[-1] == h0 + b_star
    assert all(hs[i] <= hs[i + 1] for i in range(len(hs) - 1))
    return {"steered_vals": [str(x) for x in hs]}


def main() -> None:
    c1 = check_optimal_centroid_translation()
    c2 = check_linear_vs_translation_residual()
    c3 = check_interpolation_strength_scale()
    payload = json.dumps({"c1": c1, "c2": c2, "c3": c3}, sort_keys=True).encode()
    digest = hashlib.sha256(payload).hexdigest()
    print("CHECKS=3")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
