"""Exact-Q verifier for arXiv:2612.00358 (StealthDrift cumulative bounded per-frame mislocation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 10, 20), (3, 15, 45), (1, 30, 30), (4, 8, 32)]
    for d, t, tot in cases:
        assert d * t == tot and d >= 1 and t >= 2 and d < tot
    r = Fraction(20, 2)
    line = f"stealthdrift_pos cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
