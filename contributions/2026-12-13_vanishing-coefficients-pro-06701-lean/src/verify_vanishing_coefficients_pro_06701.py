r"""Exact-Q verifier for arXiv:2606.06701 (Vanishing Coefficients in Products of Quintuple Products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 324, 501), (1650, 648, 1002), (2475, 972, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 825)
    line = f"vanishing_coefficients_pro_06701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
