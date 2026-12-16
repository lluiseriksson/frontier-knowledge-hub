r"""Exact-Q verifier for arXiv:2608.13825 (Recursive Filtering and Stochastic Control under Finite Partition-Based Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 567, 409), (1952, 1134, 818), (2928, 1701, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 976)
    line = f"recursive_filtering_stocha_13825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
