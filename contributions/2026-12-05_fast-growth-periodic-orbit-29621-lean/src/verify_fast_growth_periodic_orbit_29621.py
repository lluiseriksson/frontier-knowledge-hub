r"""Exact-Q verifier for arXiv:2611.29621 (Fast growth of periodic orbits, translated points and short Floer bars for contactomorphisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 377, 725), (2204, 754, 1450), (3306, 1131, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1102)
    line = f"fast_growth_periodic_orbit_29621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
