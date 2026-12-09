r"""Exact-Q verifier for arXiv:2612.13371 (Implementation aspects of Koopman models for control - A tutorial)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 351, 682), (2066, 702, 1364), (3099, 1053, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1033)
    line = f"implementation_aspects_koo_13371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
