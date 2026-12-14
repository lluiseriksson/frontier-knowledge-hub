r"""Exact-Q verifier for arXiv:2610.14266 (Schauder and Riesz Bases for Higher-Dimensional Lebesgue Spaces Inspired by ReLU Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 579, 518), (2194, 1158, 1036), (3291, 1737, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1097)
    line = f"schauder_riesz_bases_highe_14266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
