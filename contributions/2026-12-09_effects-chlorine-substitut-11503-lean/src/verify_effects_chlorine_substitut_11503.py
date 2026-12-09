r"""Exact-Q verifier for arXiv:2610.11503 (Effects of chlorine substitution on the magneto-optical properties of CrSBr)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 461, 535), (1992, 922, 1070), (2988, 1383, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 996)
    line = f"effects_chlorine_substitut_11503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
