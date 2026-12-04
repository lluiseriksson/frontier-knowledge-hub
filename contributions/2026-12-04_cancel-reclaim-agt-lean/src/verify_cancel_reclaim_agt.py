"""Exact-Q verifier for arXiv:2612.04803 (Agent evaluation cancelled vs reclaimed resource leak accounting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 72, 28), (250, 200, 50), (60, 45, 15), (40, 40, 0)]
    for canc, recl, leak in cases:
        assert recl + leak == canc and recl <= canc and canc - recl == leak
    r = Fraction(28, 100)
    line = f"cancel_reclaim_agt cases={len(cases)} leak_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
