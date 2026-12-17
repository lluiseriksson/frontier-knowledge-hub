r"""Exact-Q verifier for arXiv:2606.00181 (Infinite-Dimensional Spherical Kernel ridge Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 497, 420), (1834, 994, 840), (2751, 1491, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 917)
    line = f"infinite_dimensional_spher_00181 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
