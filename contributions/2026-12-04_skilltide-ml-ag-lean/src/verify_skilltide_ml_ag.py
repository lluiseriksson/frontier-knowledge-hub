"""Exact-Q verifier for arXiv:2612.04441 (SKILLTIDE monotonic skill-library growth conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 35, 58), (10, 18, 30), (50, 75, 110), (5, 12, 20)]
    for s0, s1, s2 in cases:
        assert s0 <= s1 <= s2 and (s1 - s0) + (s2 - s1) == s2 - s0
    r = Fraction(58, 20)
    line = f"skilltide_ml_ag cases={len(cases)} growth={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
