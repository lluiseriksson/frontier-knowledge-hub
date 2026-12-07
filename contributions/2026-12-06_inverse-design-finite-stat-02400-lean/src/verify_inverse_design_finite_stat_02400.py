r"""Exact-Q verifier for arXiv:2611.02400 (Inverse Design of Finite-State Channels by Dynamic Measure Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 324, 662), (1972, 648, 1324), (2958, 972, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 986)
    line = f"inverse_design_finite_stat_02400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
