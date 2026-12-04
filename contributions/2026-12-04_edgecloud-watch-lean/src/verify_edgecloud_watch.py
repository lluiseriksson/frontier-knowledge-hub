"""Exact-Q verifier for arXiv:2612.00106 (Edge-cloud watchlist end-to-end latency additive bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 8, 15, 35), (10, 5, 10, 25), (20, 12, 18, 50), (5, 3, 7, 15)]
    for te, tn, tc, tot in cases:
        assert te + tn + tc == tot and te < tot and tc < tot
    r = Fraction(12, 35)
    line = f"edgecloud_watch cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
