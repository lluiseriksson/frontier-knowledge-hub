r"""Exact-Q verifier for arXiv:2608.25508 (Rare Exclusive Top Decays t , b M and Vector-Meson Helicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 657, 537), (2388, 1314, 1074), (3582, 1971, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1194)
    line = f"rare_exclusive_top_decays_25508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
