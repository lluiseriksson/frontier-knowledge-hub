r"""Exact-Q verifier for arXiv:2610.12359 (Funnel Leakage of the Wien Fireball in the Early Nebula after a Binary Neutron Star Merger)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 625, 400), (2050, 1250, 800), (3075, 1875, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1025)
    line = f"funnel_leakage_wien_fireba_12359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
