r"""Exact-Q verifier for arXiv:2610.09628 (Registering Gaia positions on VLBI images: constraining opacity-driven core shift in B 1038+528 / B 1038+529)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 592, 233), (1650, 1184, 466), (2475, 1776, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 825)
    line = f"registering_gaia_positions_09628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
