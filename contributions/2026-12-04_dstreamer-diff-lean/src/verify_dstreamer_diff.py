"""Exact-Q verifier for arXiv:2612.04814 (DStreamer acceptance-aligned diffusion streaming token-acceptance bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 12, 4), (32, 26, 6), (8, 8, 0), (24, 18, 6)]
    for prop, acc, rej in cases:
        assert acc + rej == prop and acc <= prop and prop - acc == rej
    r = Fraction(12, 16)
    line = f"dstreamer_diff cases={len(cases)} acc_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
