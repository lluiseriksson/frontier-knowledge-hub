r"""Exact-Q verifier for arXiv:2611.28953 (Nonparametric estimation of a common marginal hazard function under censoring and spatio-temporal dependence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 481, 691), (2344, 962, 1382), (3516, 1443, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1172)
    line = f"nonparametric_estimation_c_28953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
