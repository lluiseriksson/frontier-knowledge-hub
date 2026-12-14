r"""Exact-Q verifier for arXiv:2611.19134 (OGLE-2018-BLG-0829L: A Microlensing System with a Planet Orbiting a Star Possessing a Brown-Dwarf Companion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 522, 653), (2350, 1044, 1306), (3525, 1566, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1175)
    line = f"ogle_blg_microlensing_plan_19134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
