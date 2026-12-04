"""Exact-Q verifier for arXiv:2612.03499 (Mixture-of-Readers scanpath duration convex enclosure)."""
import hashlib
from fractions import Fraction

def main():
    ws = [Fraction(2, 5), Fraction(3, 10), Fraction(3, 10)]
    ts = [Fraction(180, 1), Fraction(240, 1), Fraction(310, 1)]  # ms fixation
    mix = sum(w * t for w, t in zip(ws, ts))
    assert min(ts) <= mix <= max(ts)
    line = f"mix_ms={mix} range=[{min(ts)},{max(ts)}]"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
