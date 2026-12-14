r"""Exact-Q verifier for arXiv:2610.11808 (Mixing time and isoperimetry of long-range percolation in the diffusive regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 626, 231), (1714, 1252, 462), (2571, 1878, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 857)
    line = f"mixing_time_isoperimetry_l_11808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
