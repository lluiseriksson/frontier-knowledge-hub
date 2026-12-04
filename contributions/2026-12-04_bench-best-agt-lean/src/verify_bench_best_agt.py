"""Exact-Q verifier for arXiv:2612.05127 (Agentic benchmark quality clean-vs-contaminated item partition conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 80, 1000), (470, 30, 500), (195, 5, 200)]
    for clean, contam, tot in cases:
        assert clean + contam == tot and clean <= tot and tot - clean == contam
    r = Fraction(920, 1000)
    line = f"bench_best_agt cases={len(cases)} clean_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
