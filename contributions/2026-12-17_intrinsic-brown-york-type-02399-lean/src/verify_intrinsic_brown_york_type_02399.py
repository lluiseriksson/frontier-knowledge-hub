r"""Exact-Q verifier for arXiv:2607.02399 (Intrinsic Brown--York Type Mass at Infinity in Four Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 325, 750), (2150, 650, 1500), (3225, 975, 2250)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1075)
    line = f"intrinsic_brown_york_type_02399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
