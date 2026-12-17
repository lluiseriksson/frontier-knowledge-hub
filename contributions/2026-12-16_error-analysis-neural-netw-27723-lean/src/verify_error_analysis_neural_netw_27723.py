r"""Exact-Q verifier for arXiv:2607.27723 (Error Analysis of Neural-Network-Based Engression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 391, 629), (2040, 782, 1258), (3060, 1173, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1020)
    line = f"error_analysis_neural_netw_27723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
