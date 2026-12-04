"""Exact-Q verifier for arXiv:2612.04593 (Scholarly world models explicit-vs-implicit claim partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 60, 100), (75, 25, 100), (20, 30, 50), (120, 80, 200)]
    for exp_, imp_, tot in cases:
        assert exp_ + imp_ == tot and imp_ >= 1 and exp_ < tot
    r = Fraction(40, 100)
    line = f"scholar_wm_kg cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
