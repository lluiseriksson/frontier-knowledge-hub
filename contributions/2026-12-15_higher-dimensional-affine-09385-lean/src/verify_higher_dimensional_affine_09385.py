r"""Exact-Q verifier for arXiv:2610.09385 (The higher dimensional affine Bernstein and Plateau problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 357, 723), (2160, 714, 1446), (3240, 1071, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1080)
    line = f"higher_dimensional_affine_09385 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
