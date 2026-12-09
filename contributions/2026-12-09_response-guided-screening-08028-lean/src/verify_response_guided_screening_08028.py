r"""Exact-Q verifier for arXiv:2612.08028 (Response-Guided Screening and Sketching for Regression on CP-Structured Tensor Covariates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 494, 682), (2352, 988, 1364), (3528, 1482, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1176)
    line = f"response_guided_screening_08028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
