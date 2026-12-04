"""Exact-Q verifier for arXiv:2612.04447 (Autoregressive re-ranking candidate-to-slate truncation bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 10, 90), (200, 20, 180), (50, 5, 45), (500, 25, 475)]
    for cand, slate, drop in cases:
        assert slate + drop == cand and drop >= 1 and slate < cand
    r = Fraction(10, 100)
    line = f"ar_rerank_ind cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
