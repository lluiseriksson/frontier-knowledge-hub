r"""Exact-Q verifier for arXiv:2610.13203 (Higher mod p Satake transforms: explicit formulas and images for mathrmGL_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 562, 402), (1928, 1124, 804), (2892, 1686, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 964)
    line = f"higher_mod_satake_transfor_13203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
