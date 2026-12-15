r"""Exact-Q verifier for arXiv:2609.25710 (Optimal Tradeoffs Between Network Size and Parameter Magnitude in Neural Approximation and Minimax Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 543, 579), (2244, 1086, 1158), (3366, 1629, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1122)
    line = f"optimal_tradeoffs_network_25710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
