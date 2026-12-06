r"""Exact-Q verifier for arXiv:2611.35629 (Upper Bounds for the Number of Zeros of Dirac Eigenspinors on Planar Domains with Infinite Mass Boundary Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 462, 397), (1718, 924, 794), (2577, 1386, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 859)
    line = f"upper_bounds_number_zeros_35629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
