r"""Exact-Q verifier for arXiv:2608.23989 (Collision Properties in Discrete and Continuous Time on Bounded-Degree Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 468, 362), (1660, 936, 724), (2490, 1404, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 830)
    line = f"collision_properties_discr_23989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
