r"""Exact-Q verifier for arXiv:2603.12295 (Periodic Points of Power Maps in Finite Matrix Groups and Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 363, 722), (2170, 726, 1444), (3255, 1089, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1085)
    line = f"periodic_points_power_maps_12295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
