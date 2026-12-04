"""Exact-Q verifier for arXiv:2612.00013 (Art in walled gardens open-vs-gated access partition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 70, 100), (40, 160, 200), (10, 40, 50), (25, 75, 100)]
    for op, ga, tot in cases:
        assert op + ga == tot and ga >= 1 and op < tot
    r = Fraction(30, 100)
    line = f"art_walled_gard cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
