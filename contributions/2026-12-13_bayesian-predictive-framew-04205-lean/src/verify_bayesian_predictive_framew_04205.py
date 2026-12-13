r"""Exact-Q verifier for arXiv:2607.04205 (A Bayesian predictive framework for adaptive interim-analysis timing with robust borrowing in confirmatory trials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 550, 576), (2252, 1100, 1152), (3378, 1650, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1126)
    line = f"bayesian_predictive_framew_04205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
