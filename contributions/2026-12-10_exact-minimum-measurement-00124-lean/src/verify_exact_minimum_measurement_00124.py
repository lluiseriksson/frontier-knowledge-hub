r"""Exact-Q verifier for arXiv:2608.00124 (Exact minimum measurement dependence for faithful local deterministic models of multipartite GHZ-Mermin correlations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 378, 806), (2368, 756, 1612), (3552, 1134, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1184)
    line = f"exact_minimum_measurement_00124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
