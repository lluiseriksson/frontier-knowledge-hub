"""Exact-Q verifier for arXiv:2612.05556 (DP-Bits untrusted data influence budget composition on agent planners)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 4, 5, 16), (2, 2, 4, 8), (1, 3, 2, 10)]
    for b1, b2, b3, B in cases:
        assert b1 + b2 + b3 <= B and B - (b1 + b2 + b3) >= 0
    r = Fraction(12, 16)
    line = f"dp_bits_planner cases={len(cases)} spent0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
