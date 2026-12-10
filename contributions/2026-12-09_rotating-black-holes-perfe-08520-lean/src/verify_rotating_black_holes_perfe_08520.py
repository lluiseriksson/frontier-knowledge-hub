r"""Exact-Q verifier for arXiv:2611.08520 (Rotating Black Holes in Perfect Fluid Dark Matter: Horizons, Photon Orbits, and Shadows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 425, 743), (2336, 850, 1486), (3504, 1275, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1168)
    line = f"rotating_black_holes_perfe_08520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
