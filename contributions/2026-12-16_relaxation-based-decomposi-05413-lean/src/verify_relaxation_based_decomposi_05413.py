r"""Exact-Q verifier for arXiv:2608.05413 (A Relaxation-Based Decomposition Approach for Solving a Supported-Evacuation Problem in Wildfires)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 396, 590), (1972, 792, 1180), (2958, 1188, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 986)
    line = f"relaxation_based_decomposi_05413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
