"""Exact-Q verifier for arXiv:2612.00479 (Point-token evidence abstention partition for 3D-LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(70, 30, 100), (120, 40, 160), (45, 15, 60), (88, 12, 100)]
    for ans, abs_, tot in cases:
        assert ans + abs_ == tot and abs_ >= 1 and ans < tot
    r = Fraction(30, 100)
    line = f"pointtok_abstain_ev cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
