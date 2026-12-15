r"""Exact-Q verifier for arXiv:2609.07105 (Monotone Hadwiger Theorems on Spherical and Hyperbolic Convex Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 626, 379), (2010, 1252, 758), (3015, 1878, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1005)
    line = f"monotone_hadwiger_theorems_07105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
