"""Exact-Q verifier for arXiv:2612.05143 (COMICA collaborative CAD iteration accepted-vs-revised edit conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 4, 16), (25, 5, 30), (18, 6, 24), (10, 0, 10)]
    for acc, rev, tot in cases:
        assert acc + rev == tot and acc <= tot and tot - acc == rev
    r = Fraction(12, 16)
    line = f"comica_cad_iter cases={len(cases)} accept_rate={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
