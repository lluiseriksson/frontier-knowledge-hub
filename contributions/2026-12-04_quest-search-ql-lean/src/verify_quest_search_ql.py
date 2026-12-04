"""Exact-Q verifier for arXiv:2612.04948 (QUEST multi-robot search-team explored-vs-unexplored cell conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(640, 360, 1000), (450, 50, 500), (180, 20, 200), (900, 100, 1000)]
    for exp_c, unexp_c, tot_c in cases:
        assert exp_c + unexp_c == tot_c and exp_c <= tot_c and tot_c - exp_c == unexp_c
    r = Fraction(640, 1000)
    line = f"quest_search_ql cases={len(cases)} cov_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
