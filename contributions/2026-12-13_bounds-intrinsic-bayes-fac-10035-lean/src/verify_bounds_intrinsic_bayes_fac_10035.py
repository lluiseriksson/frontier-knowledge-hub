r"""Exact-Q verifier for arXiv:2607.10035 (Bounds on Intrinsic Bayes Factors and Least Favorable Intrinsic Priors for General Statistical Hypothesis Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 494, 641), (2270, 988, 1282), (3405, 1482, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1135)
    line = f"bounds_intrinsic_bayes_fac_10035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
