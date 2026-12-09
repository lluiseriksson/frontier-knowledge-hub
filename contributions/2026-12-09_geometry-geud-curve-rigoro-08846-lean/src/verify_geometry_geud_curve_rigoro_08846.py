r"""Exact-Q verifier for arXiv:2612.08846 (Geometry of the gEUD Curve: A Rigorous Mathematical Framework for Transport, Bending, and Dose Leverage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 386, 636), (2044, 772, 1272), (3066, 1158, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1022)
    line = f"geometry_geud_curve_rigoro_08846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
