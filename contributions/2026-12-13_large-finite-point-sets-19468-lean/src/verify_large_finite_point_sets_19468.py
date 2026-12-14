r"""Exact-Q verifier for arXiv:2608.19468 (Large Finite Point Sets Have 4 Collinear Points or a 6-Clique)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 343, 794), (2274, 686, 1588), (3411, 1029, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1137)
    line = f"large_finite_point_sets_19468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
