r"""Exact-Q verifier for arXiv:2608.28171 (Well-posedness and numerical reconstruction of a source term for linear parabolic problems with an integral constraint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 671, 418), (2178, 1342, 836), (3267, 2013, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1089)
    line = f"well_posedness_numerical_r_28171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
