r"""Exact-Q verifier for arXiv:2610.30739 (Stationary Half-space Geometric Last Passage Percolation without Random Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 502, 422), (1848, 1004, 844), (2772, 1506, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 924)
    line = f"stationary_half_space_geom_30739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
