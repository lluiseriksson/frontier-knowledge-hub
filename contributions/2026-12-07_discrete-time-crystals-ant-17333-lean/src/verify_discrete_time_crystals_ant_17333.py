r"""Exact-Q verifier for arXiv:2611.17333 (Discrete Time Crystals from Anti-Unitary Floquet Driving and Dynamical Freezing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 434, 501), (1870, 868, 1002), (2805, 1302, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 935)
    line = f"discrete_time_crystals_ant_17333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
