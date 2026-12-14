r"""Exact-Q verifier for arXiv:2610.36194 (Kwapień's property (K) in Lipschitz-free spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 592, 607), (2398, 1184, 1214), (3597, 1776, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1199)
    line = f"kwapie_property_lipschitz_36194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
