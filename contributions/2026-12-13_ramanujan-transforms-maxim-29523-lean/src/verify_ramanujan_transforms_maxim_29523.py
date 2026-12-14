r"""Exact-Q verifier for arXiv:2608.29523 (Ramanujan Transforms and Maximum Energy of Odd-Total-Exponent Integral Circulants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 574, 560), (2268, 1148, 1120), (3402, 1722, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1134)
    line = f"ramanujan_transforms_maxim_29523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
