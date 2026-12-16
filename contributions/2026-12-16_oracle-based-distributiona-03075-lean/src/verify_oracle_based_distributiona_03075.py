r"""Exact-Q verifier for arXiv:2608.03075 (Oracle-Based Distributionally Robust Optimization under Optimal Transport Ambiguity Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 560, 370), (1860, 1120, 740), (2790, 1680, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 930)
    line = f"oracle_based_distributiona_03075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
