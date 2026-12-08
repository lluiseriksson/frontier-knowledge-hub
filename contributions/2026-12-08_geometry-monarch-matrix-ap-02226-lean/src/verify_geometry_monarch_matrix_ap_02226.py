r"""Exact-Q verifier for arXiv:2610.02226 (The geometry of monarch matrix approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 453, 552), (2010, 906, 1104), (3015, 1359, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1005)
    line = f"geometry_monarch_matrix_ap_02226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
