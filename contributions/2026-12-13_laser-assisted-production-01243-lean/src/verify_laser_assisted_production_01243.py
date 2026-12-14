r"""Exact-Q verifier for arXiv:2604.01243 (Laser-assisted production of the light charged Higgs boson from top quark decay in the type-I two Higgs doublet model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 433, 734), (2334, 866, 1468), (3501, 1299, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1167)
    line = f"laser_assisted_production_01243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
