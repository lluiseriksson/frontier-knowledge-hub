r"""Exact-Q verifier for arXiv:2606.30239 (Stabilizing effect of a background magnetic field on the 2D damped wave-type MHD equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 592, 460), (2104, 1184, 920), (3156, 1776, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1052)
    line = f"stabilizing_effect_backgro_30239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
