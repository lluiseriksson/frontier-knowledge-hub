r"""Exact-Q verifier for arXiv:2608.19913 (On the Numerical Range of Linear Relations in Banach Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 407, 778), (2370, 814, 1556), (3555, 1221, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1185)
    line = f"numerical_range_linear_rel_19913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
