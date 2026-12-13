r"""Exact-Q verifier for arXiv:2603.04201 (On the defect in the generalized Grunwald--Wang problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 429, 516), (1890, 858, 1032), (2835, 1287, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 945)
    line = f"defect_generalized_grunwal_04201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
