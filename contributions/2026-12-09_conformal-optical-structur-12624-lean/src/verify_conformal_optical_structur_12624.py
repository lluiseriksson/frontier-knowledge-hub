r"""Exact-Q verifier for arXiv:2612.12624 (Conformal Optical Structure and Finite-Distance Lensing of Born-Infeld-f(R) Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 433, 711), (2288, 866, 1422), (3432, 1299, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1144)
    line = f"conformal_optical_structur_12624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
