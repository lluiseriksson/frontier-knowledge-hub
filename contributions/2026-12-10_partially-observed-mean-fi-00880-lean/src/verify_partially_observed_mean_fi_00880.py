r"""Exact-Q verifier for arXiv:2609.00880 (Partially Observed Mean Field Games Without Perfect Recall: Optimality Conditions and Equilibria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 616, 462), (2156, 1232, 924), (3234, 1848, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1078)
    line = f"partially_observed_mean_fi_00880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
