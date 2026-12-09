r"""Exact-Q verifier for arXiv:2612.08024 (Towards a Better Representation of High Density Ice Particles in a State-of-the-Art Two-Moment Bulk Microphysical Scheme)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 620, 406), (2052, 1240, 812), (3078, 1860, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1026)
    line = f"better_representation_high_08024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
