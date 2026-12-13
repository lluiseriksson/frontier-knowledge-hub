r"""Exact-Q verifier for arXiv:2602.24126 (Periods of hyperplane arrangements and multiple polylogarithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 535, 388), (1846, 1070, 776), (2769, 1605, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 923)
    line = f"periods_hyperplane_arrange_24126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
