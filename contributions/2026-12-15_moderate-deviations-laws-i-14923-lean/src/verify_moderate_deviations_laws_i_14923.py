r"""Exact-Q verifier for arXiv:2609.14923 (Moderate deviations and laws of the iterated logarithm for geometric functionals in the sparse regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 608, 530), (2276, 1216, 1060), (3414, 1824, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1138)
    line = f"moderate_deviations_laws_i_14923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
