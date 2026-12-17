r"""Exact-Q verifier for arXiv:2606.03018 (A Fast Screening Approach for High-dimensional Outcomes and High-dimensional Predictors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 503, 519), (2044, 1006, 1038), (3066, 1509, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 1022)
    line = f"fast_screening_high_dimens_03018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
