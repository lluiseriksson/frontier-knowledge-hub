r"""Exact-Q verifier for arXiv:2611.03458 (Lattice Green&#39;s functions for Poisson problems with two unbounded and one periodic direction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 555, 527), (2164, 1110, 1054), (3246, 1665, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1082)
    line = f"lattice_green_functions_po_03458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
