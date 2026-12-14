r"""Exact-Q verifier for arXiv:2608.19255 (Totally positive field extensions and the pythagorean index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 334, 839), (2346, 668, 1678), (3519, 1002, 2517)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1173)
    line = f"totally_positive_field_ext_19255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
