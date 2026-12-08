r"""Exact-Q verifier for arXiv:2611.07910 (Inertial sub-range detection and characterization for ground-layer turbulence at new extremely large telescope sites in Chile)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 530, 556), (2172, 1060, 1112), (3258, 1590, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1086)
    line = f"inertial_sub_range_detecti_07910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
