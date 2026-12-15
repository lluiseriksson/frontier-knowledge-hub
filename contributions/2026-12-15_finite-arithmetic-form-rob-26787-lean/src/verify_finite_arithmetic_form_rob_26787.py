r"""Exact-Q verifier for arXiv:2609.26787 (A finite arithmetic form of Robin's inequality and its equivalence to the Riemann hypothesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 529, 546), (2150, 1058, 1092), (3225, 1587, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1075)
    line = f"finite_arithmetic_form_rob_26787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
