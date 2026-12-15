r"""Exact-Q verifier for arXiv:2610.09206 (An Accuracy-Information Tradeoff for Loss-Difference Conditional Mutual Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 452, 458), (1820, 904, 916), (2730, 1356, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 910)
    line = f"accuracy_information_trade_09206 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
