"""Exact-Q verifier for arXiv:2612.05954 (HypOC ranking-based classification pairwise vs linear-prompting cost)."""
import hashlib
from fractions import Fraction

def main():
    # Scoring K >= 3 classes linearly takes K calls vs K*(K-1) ordered pairwise comparisons: K < K*(K-1)
    cases = [3, 5, 10, 20]
    for K in cases:
        assert K < K * (K - 1)
    r = Fraction(10, 10 * 9)
    line = f"hypoc_rank_cls cases={len(cases)} ratio10={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
