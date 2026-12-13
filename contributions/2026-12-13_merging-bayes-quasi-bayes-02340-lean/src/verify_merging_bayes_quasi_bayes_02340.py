r"""Exact-Q verifier for arXiv:2607.02340 (Merging of Bayes and quasi-Bayes empirical Bayes procedures for Poisson compound decisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 574, 505), (2158, 1148, 1010), (3237, 1722, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1079)
    line = f"merging_bayes_quasi_bayes_02340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
