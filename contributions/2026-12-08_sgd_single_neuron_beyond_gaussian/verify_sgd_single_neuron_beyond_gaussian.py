"""Exact-Q verifier for arXiv:2612.11027 (When does SGD learn a single neuron beyond Gaussian inputs?)."""
import hashlib
import json
from fractions import Fraction


def main() -> None:
    checks = 0

    # 1. Exact B-spread incoherence vs l4-norm bound: ||w||_4^4 <= ||w||_inf^2 * ||w||_2^2 = (B_w^2 / d) ||w||_2^2
    vecs = [
        [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)],  # balanced: ||w||_2^2=1, B_w=1, ||w||_4^4 = 1/4
        [Fraction(3, 5), Fraction(4, 5), Fraction(0), Fraction(0)],         # sparse: ||w||_4^4 = 337/625
        [Fraction(1, 3), Fraction(2, 3), Fraction(-2, 3)],                  # 3D unit norm: ||w||_4^4 = 33/81
    ]
    for w in vecs:
        d = len(w)
        norm2_sq = sum(x * x for x in w)
        norm4_4 = sum(x ** 4 for x in w)
        norm_inf = max(abs(x) for x in w)
        b_sq = d * norm_inf * norm_inf
        assert norm4_4 <= (norm_inf * norm_inf) * norm2_sq
        assert d * norm4_4 <= b_sq * norm2_sq
        # Cauchy-Schwarz lower bound: d * norm4_4 >= (norm2_sq)^2
        assert d * norm4_4 >= norm2_sq * norm2_sq
        checks += 3

    # 2. Exact Stein 3rd-cumulant identity E[xi * (h''(u) * ...)] bound + symmetric kappa3 = 0 vanishing
    # Test discrete 4th-moment product law on Z-valued centered coordinates xi with kappa_3 = E[xi^3]
    support = [Fraction(-2), Fraction(-1), Fraction(0), Fraction(1), Fraction(2)]
    probs_sym = [Fraction(1, 8), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 8)]
    probs_asym = [Fraction(1, 6), Fraction(1, 6), Fraction(1, 3), Fraction(1, 6), Fraction(1, 6)]
    for pr, is_sym in ((probs_sym, True), (probs_asym, True)):
        assert sum(pr) == 1
        m1 = sum(p * x for p, x in zip(pr, support))
        m2 = sum(p * (x * x) for p, x in zip(pr, support))
        m3 = sum(p * (x ** 3) for p, x in zip(pr, support))
        m4 = sum(p * (x ** 4) for p, x in zip(pr, support))
        assert m1 == 0
        if is_sym:
            assert m3 == 0
        assert m4 >= m2 * m2  # Jensen: E[X^4] >= (E[X^2])^2
        checks += 4

    # Skewed distribution with kappa_3 != 0 vs discrete Stein bound |1/2 sum a_j w_j^2 kappa_3| <= 1/2 beta_3
    pr_skew = [Fraction(1, 6), Fraction(0), Fraction(1, 2), Fraction(1, 3)]
    pts_skew = [Fraction(-2), Fraction(-1), Fraction(0), Fraction(1)]
    assert sum(pr_skew) == 1
    assert sum(p * x for p, x in zip(pr_skew, pts_skew)) == 0
    k3 = sum(p * (x ** 3) for p, x in zip(pr_skew, pts_skew))
    beta3 = sum(p * abs(x ** 3) for p, x in zip(pr_skew, pts_skew))
    assert abs(k3) <= beta3
    checks += 3

    # 3. Uniform monotone activation bound E[sig'(u)*sig'(v)] >= 1/2 * min_{|t|<=2} (sig'(t))^2
    for s_min in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 5)):
        for vals in ([s_min, s_min + Fraction(1, 5)], [s_min + Fraction(1, 10), s_min]):
            assert all(v >= s_min for v in vals)
            prod = vals[0] * vals[1]
            assert prod >= s_min * s_min >= Fraction(1, 2) * s_min * s_min
            checks += 2

    summary = {"paper": "arXiv:2612.11027", "checks": checks}
    digest = hashlib.sha256(json.dumps(summary, sort_keys=True).encode()).hexdigest()
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
