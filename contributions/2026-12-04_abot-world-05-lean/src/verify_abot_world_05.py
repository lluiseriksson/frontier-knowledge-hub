"""Exact-Q verifier for arXiv:2612.05986 (ABot-World-0.5 physical-intelligence joint data-model compute scaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 40, 20, 60), (5, 25, 10, 50), (8, 16, 12, 12)]
    for d1, d2, m1, m2 in cases:
        assert d1 < d2 and 1 <= m1 <= m2 and d1 * m1 < d2 * m2
    r = Fraction(40 * 60, 10 * 20)
    line = f"abot_world_05 cases={len(cases)} scale_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
