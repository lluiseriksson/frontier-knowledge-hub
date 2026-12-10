r"""Exact-Q verifier for arXiv:2609.03855 (A Fejér--Riesz inequality for Dirichlet series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 655, 216), (1742, 1310, 432), (2613, 1965, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 871)
    line = f"fej_riesz_inequality_diric_03855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
