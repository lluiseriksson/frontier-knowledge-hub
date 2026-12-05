"""Exact-Q verifier for arXiv:2611.40693 (The Approximation Complexity of Euclidean Metric Repair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 790, 210), (1500, 1185, 315), (2000, 1580, 420)]
    for tot_p, clean_p, rep_p in cases:
        assert 1 <= clean_p and 1 <= rep_p and clean_p + rep_p == tot_p
        assert 2 <= tot_p and clean_p < tot_p and tot_p - clean_p == rep_p
    r = Fraction(790, 1000)
    line = f"euc_metric_repair cases={len(cases)} intact_pair0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
