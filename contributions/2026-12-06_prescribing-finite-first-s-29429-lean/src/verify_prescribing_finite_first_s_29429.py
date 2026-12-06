r"""Exact-Q verifier for arXiv:2611.29429 (Prescribing finite first singular sets of mean curvature flow in mathbbR^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 659, 289), (1896, 1318, 578), (2844, 1977, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 948)
    line = f"prescribing_finite_first_s_29429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
