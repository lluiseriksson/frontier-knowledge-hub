"""Pure-stdlib exact rational verifier for arXiv:2612.11199 (Uniform Hurwitz stability)."""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json


def poly_from_neg_roots(roots: list[Fraction]) -> list[Fraction]:
    """Return monic descending coefficients [a_0=1, a_1, ..., a_n] of prod_i (x + r_i), where actual roots are -r_i."""
    coeffs = [Fraction(1)]
    for r in roots:
        nxt = [Fraction(0)] * (len(coeffs) + 1)
        for idx, c in enumerate(coeffs):
            nxt[idx] += c
            nxt[idx + 1] += c * r
        coeffs = nxt
    return coeffs


def hurwitz_det_3(a: list[Fraction]) -> tuple[Fraction, Fraction, Fraction]:
    """Exact Hurwitz minors Delta_1, Delta_2, Delta_3 for monic degree-3 x^3 + a1 x^2 + a2 x + a3."""
    a1, a2, a3 = a[1], a[2], a[3]
    d1 = a1
    d2 = a1 * a2 - a3
    d3 = a3 * d2
    return d1, d2, d3


def main() -> None:
    checks = 0
    transcript: list[str] = []

    # 1. Lemma lem:ness: for g(x) = prod_{i=1}^l (rho_i - x) = c_0 - c_1 x + ... + (-1)^l c_l x^l
    # with rho_i >= delta > 0, verify c_0 / c_1 = 1 / sum (1/rho_i) >= delta / l (strict when distinct!)
    root_families = [
        [Fraction(1, 2), Fraction(1), Fraction(3)],
        [Fraction(2), Fraction(2), Fraction(2), Fraction(2)],
        [Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(5), Fraction(10)],
    ]
    for rhos in root_families:
        l_deg = len(rhos)
        delta = min(rhos)
        # g(x) = prod (rho_i - x): c_0 = prod rho_i, c_1 = sum_i prod_{j != i} rho_j => c_0 / c_1 = 1 / sum (1 / rho_i)
        c0 = Fraction(1)
        for r in rhos:
            c0 *= r
        c1 = sum(c0 / r for r in rhos)
        ratio = c0 / c1
        checks += 1
        assert ratio >= delta / l_deg
        if len(set(rhos)) == 1:
            checks += 1
            assert ratio == delta / l_deg
        else:
            checks += 1
            assert ratio > delta / l_deg

    # 2. Lemma lem:roots and Theorem th:main for n = 3 with unbounded coefficient family parameterized by M >= 1
    # Take roots -r_1 = -1, -r_2 = -2, -r_3 = -M -> r_i >= 1 (even as M -> infinity!).
    # Then a_1 = 3 + M, a_2 = 2 + 3M, a_3 = 2M; Delta_2 = a_1*a_2 - a_3 = (3+M)(2+3M) - 2M = 3M^2 + 9M + 6.
    # Roots of tilde{Delta}_2(s) are -(r_i + r_j)/2 = {-3/2, -(1+M)/2, -(2+M)/2} -> product vs sum!
    for m_val in (1, 2, 5, 20, 100, 1000):
        roots = [Fraction(1), Fraction(2), Fraction(m_val)]
        a = poly_from_neg_roots(roots)
        a1, a2, a3 = a[1], a[2], a[3]
        d1, d2, d3 = hurwitz_det_3(a)
        checks += 1
        assert d1 > 0 and d2 > 0 and d3 > 0
        # Pairwise half-sums (r_i + r_j)/2 for i < j: number of pairs = 3*(3-1)//2 = 3
        pair_sums = [(roots[i] + roots[j]) / 2 for i in range(3) for j in range(i + 1, 3)]
        assert len(pair_sums) == 3
        # Exact identity Delta_2 / Delta_2' = 1 / sum_{i<j} (2 / (r_i + r_j)) for degree 3!
        # Let's check: tilde{Delta}_2(0) = Delta_2 = (r_1+r_2)(r_1+r_3)(r_2+r_3) = 3 * 2 * (1+M) * (2+M) / 2?
        # Wait: (1+2)(1+M)(2+M) = 3*(1+M)*(2+M) = 3*(M^2 + 3M + 2) = 3M^2 + 9M + 6 == d2!
        checks += 1
        assert d2 == (roots[0] + roots[1]) * (roots[0] + roots[2]) * (roots[1] + roots[2])
        # Shifted derivative tilde{Delta}_2'(0) / tilde{Delta}_2(0) equals sum 1 / ((r_i + r_j)/2)
        d2_shift = poly_from_neg_roots(pair_sums)
        inv_ratio = d2_shift[-2] / d2_shift[-1]
        checks += 1
        assert inv_ratio == sum(Fraction(1) / p for p in pair_sums)
        eps1 = Fraction(1) / inv_ratio
        eps2 = a3 / a2
        delta_star = min(min(roots), min(pair_sums))
        # Corollary col:delta-estimates lower bound: eps >= 2 * delta^* / (n * (n - 1)) = delta^* / 3 for n = 3
        checks += 1
        assert eps1 >= Fraction(2) * delta_star / (3 * 2)
        checks += 1
        assert eps2 >= delta_star / 3
        # Check uniformity as M -> 1000: eps2 stays bounded below >= 2/5 for all M >= 1!
        checks += 1
        assert eps2 == Fraction(2 * m_val, 3 * m_val + 2) >= Fraction(2, 5)

    # 3. Degree-n comparison remark col:delta-estimates: 2/(n(n-1)) <= 1/n whenever n >= 3
    for n in range(3, 15):
        pairs = n * (n - 1) // 2
        checks += 1
        assert pairs >= n
        checks += 1
        assert Fraction(2, n * (n - 1)) <= Fraction(1, n)

    transcript.append(f"CHECKS={checks}")
    transcript.append("RATIO_M1000=" + str(Fraction(2000, 3002)))
    digest = hashlib.sha256("\n".join(transcript).encode("utf-8")).hexdigest()
    print(json.dumps({"arxiv": "2612.11199", "checks": checks, "sha256": digest}))
    print(f"CHECKS={checks}")
    print(f"CERT_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
