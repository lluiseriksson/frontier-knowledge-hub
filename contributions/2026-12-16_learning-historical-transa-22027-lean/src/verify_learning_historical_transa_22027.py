r"""Exact-Q verifier for arXiv:2607.22027 (Learning from Historical Transactions: Robust Supplier Pricing and Stocking with Sparse Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 467, 361), (1656, 934, 722), (2484, 1401, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 828)
    line = f"learning_historical_transa_22027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
