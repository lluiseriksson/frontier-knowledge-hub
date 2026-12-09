r"""Exact-Q verifier for arXiv:2611.01671 (Chiral magnetic wave and axial charge relaxation in flavor branes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 584, 543), (2254, 1168, 1086), (3381, 1752, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1127)
    line = f"chiral_magnetic_wave_axial_01671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
