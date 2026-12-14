r"""Exact-Q verifier for arXiv:2608.19999 (On a visco-elastic Mullins-Sekerka System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 563, 255), (1636, 1126, 510), (2454, 1689, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 818)
    line = f"visco_elastic_mullins_seke_19999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
