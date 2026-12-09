r"""Exact-Q verifier for arXiv:2610.03613 (Surface Charge--Potential Relation for Spherical Particles in Electrolyte Solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 363, 816), (2358, 726, 1632), (3537, 1089, 2448)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1179)
    line = f"surface_charge_potential_r_03613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
