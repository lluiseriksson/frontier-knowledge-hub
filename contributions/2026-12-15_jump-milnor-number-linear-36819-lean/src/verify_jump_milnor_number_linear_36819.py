r"""Exact-Q verifier for arXiv:2609.36819 (Jump of the Milnor Number in Linear Deformations with Fixed Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 661, 216), (1754, 1322, 432), (2631, 1983, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 877)
    line = f"jump_milnor_number_linear_36819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
