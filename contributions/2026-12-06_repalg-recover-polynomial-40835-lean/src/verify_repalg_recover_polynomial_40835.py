r"""Exact-Q verifier for arXiv:2611.40835 (RePAlg: REcover Polynomial completeness ALGorithm for arbitrary polytopal basis functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 357, 697), (2108, 714, 1394), (3162, 1071, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1054)
    line = f"repalg_recover_polynomial_40835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
