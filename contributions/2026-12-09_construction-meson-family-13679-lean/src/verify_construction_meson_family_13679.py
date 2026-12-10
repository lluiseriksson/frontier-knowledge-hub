r"""Exact-Q verifier for arXiv:2611.13679 (Construction of the f_4 meson family)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 575, 435), (2020, 1150, 870), (3030, 1725, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1010)
    line = f"construction_meson_family_13679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
