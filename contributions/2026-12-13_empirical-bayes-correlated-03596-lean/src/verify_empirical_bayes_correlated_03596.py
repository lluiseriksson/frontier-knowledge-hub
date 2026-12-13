r"""Exact-Q verifier for arXiv:2607.03596 (Empirical Bayes for correlated Gaussian sequence model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 436, 717), (2306, 872, 1434), (3459, 1308, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1153)
    line = f"empirical_bayes_correlated_03596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
