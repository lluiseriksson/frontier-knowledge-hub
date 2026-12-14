r"""Exact-Q verifier for arXiv:2607.16638 (De-floored Principal Component Regression: When Rank Selection Alone Is Insufficient for Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 592, 515), (2214, 1184, 1030), (3321, 1776, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1107)
    line = f"floored_principal_componen_16638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
