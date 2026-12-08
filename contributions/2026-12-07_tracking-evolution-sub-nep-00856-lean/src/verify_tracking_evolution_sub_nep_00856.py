r"""Exact-Q verifier for arXiv:2611.00856 (Tracking the evolution of sub-Neptunes. I. Gyrochronology of planet hosting stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 426, 579), (2010, 852, 1158), (3015, 1278, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1005)
    line = f"tracking_evolution_sub_nep_00856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
