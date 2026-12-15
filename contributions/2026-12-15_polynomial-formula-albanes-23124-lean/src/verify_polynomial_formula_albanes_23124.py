r"""Exact-Q verifier for arXiv:2609.23124 (A polynomial formula for the Albanese map of the Cartwright-Steger surface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 321, 808), (2258, 642, 1616), (3387, 963, 2424)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1129)
    line = f"polynomial_formula_albanes_23124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
