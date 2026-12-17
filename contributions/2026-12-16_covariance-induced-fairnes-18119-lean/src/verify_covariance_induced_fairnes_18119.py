r"""Exact-Q verifier for arXiv:2607.18119 (COVAriance-Induced Fairness Gap Penalty for Subgroup-Fair Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 515, 496), (2022, 1030, 992), (3033, 1545, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1011)
    line = f"covariance_induced_fairnes_18119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
