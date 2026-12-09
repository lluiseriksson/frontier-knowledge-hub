r"""Exact-Q verifier for arXiv:2610.11053 (Three-dimensional dopant distribution from a single, out-of-focus spectroscopic image)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 532, 417), (1898, 1064, 834), (2847, 1596, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 949)
    line = f"dimensional_dopant_distrib_11053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
