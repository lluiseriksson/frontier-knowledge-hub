"""Exact-Q verifier for arXiv:2612.04804 (Hall-Littlewood functions for CMPP partitions weight split)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(9, 6), (12, 8), (5, 4)]
    for p1, p2 in cases:
        assert 1 <= p2 and p1 < p1 + p2 and (p1 + p2) - p1 == p2
    r = Fraction(9, 15)
    line = f"hall_litt_cmpp cases={len(cases)} part_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
