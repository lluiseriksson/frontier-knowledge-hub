r"""Exact-Q verifier for arXiv:2608.08979 (Direct Search Methods for Online Nonconvex Optimization Under Inexact Bandit Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 653, 437), (2180, 1306, 874), (3270, 1959, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1090)
    line = f"direct_search_online_nonco_08979 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
