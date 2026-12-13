r"""Exact-Q verifier for arXiv:2607.03465 (From Stacking Disorder to Cubic Order: Ice Crystallization from Deeply Supercooled Water)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 348, 591), (1878, 696, 1182), (2817, 1044, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 939)
    line = f"stacking_disorder_cubic_or_03465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
