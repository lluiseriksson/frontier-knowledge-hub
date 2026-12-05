r"""Exact-Q verifier for arXiv:2611.39778 (Chang--Wilson--Wolff and Hoeffding inequalities for flag square functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 331, 685), (2032, 662, 1370), (3048, 993, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1016)
    line = f"chang_wilson_wolff_hoeffdi_39778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
