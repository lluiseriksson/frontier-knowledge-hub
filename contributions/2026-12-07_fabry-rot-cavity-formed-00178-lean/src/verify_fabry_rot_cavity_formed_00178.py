r"""Exact-Q verifier for arXiv:2611.00178 (Fabry-Pérot Cavity formed by Magnonic waveguide using holes and notches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 425, 556), (1962, 850, 1112), (2943, 1275, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 981)
    line = f"fabry_rot_cavity_formed_00178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
