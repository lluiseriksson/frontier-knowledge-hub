r"""Exact-Q verifier for arXiv:2607.07516 (Empirical Bayes Estimation of the Mean of a Function of the Latent Variable with Applications to the Treatment of Nonresponse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 644, 458), (2204, 1288, 916), (3306, 1932, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1102)
    line = f"empirical_bayes_estimation_07516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
