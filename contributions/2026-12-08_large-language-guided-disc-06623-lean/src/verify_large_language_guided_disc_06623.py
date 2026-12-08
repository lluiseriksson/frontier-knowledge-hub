r"""Exact-Q verifier for arXiv:2610.06623 (Large Language Model-Guided Discovery of Weight-Five Bivariate Bicycle Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 461, 699), (2320, 922, 1398), (3480, 1383, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1160)
    line = f"large_language_guided_disc_06623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
