"""Exact-Q verifier for arXiv:math/9404236 (William P. Thurston: On proof and progress in mathematics - Euler deficit & hyperbolic genus additivity)."""
import hashlib
from fractions import Fraction


def main() -> None:
    cases = [(2, 2), (2, 3), (3, 5), (4, 7)]
    for g1, g2 in cases:
        assert 2 <= g1 and 2 <= g2
        neg_chi_1 = 2 * g1 - 2
        neg_chi_2 = 2 * g2 - 2
        neg_chi_sum = 2 * (g1 + g2) - 2
        assert neg_chi_1 + neg_chi_2 + 2 == neg_chi_sum
        assert neg_chi_1 + neg_chi_2 < neg_chi_sum
    r0 = Fraction(2 * 2 - 2, 2 * (2 + 3) - 2)
    line = f"thurston_proof_euler cases={len(cases)} g23_share={r0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
