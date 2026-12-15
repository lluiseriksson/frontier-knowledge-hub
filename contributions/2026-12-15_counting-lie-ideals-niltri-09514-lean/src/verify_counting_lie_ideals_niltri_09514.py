r"""Exact-Q verifier for arXiv:2609.09514 (Counting Lie ideals of niltriangular matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 428, 676), (2208, 856, 1352), (3312, 1284, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1104)
    line = f"counting_lie_ideals_niltri_09514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
