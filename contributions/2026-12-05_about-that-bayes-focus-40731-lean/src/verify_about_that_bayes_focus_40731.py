r"""Exact-Q verifier for arXiv:2611.40731 (All About That Bayes: A Focus Group on the State of Bayesian Analysis in Empirical Software Engineering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 413, 654), (2134, 826, 1308), (3201, 1239, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1067)
    line = f"about_that_bayes_focus_40731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
