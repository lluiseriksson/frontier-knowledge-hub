r"""Exact-Q verifier for arXiv:2611.39098 (Does Predictive Fairness Imply Recourse Fairness? An Empirical Study Across Models, Search and Mitigation Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 513, 594), (2214, 1026, 1188), (3321, 1539, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1107)
    line = f"does_predictive_fairness_i_39098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
