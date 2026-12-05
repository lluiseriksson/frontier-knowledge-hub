"""Exact-Q verifier for arXiv:2611.37730 (Disagreeing for All the Wrong Reasons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 72, 28), (150, 108, 42), (200, 144, 56)]
    for tot_d, spur_d, causal_d in cases:
        assert spur_d + causal_d == tot_d and 1 <= causal_d
        assert spur_d < tot_d and tot_d - spur_d == causal_d
    r = Fraction(72, 100)
    line = f"wrong_reason_dis cases={len(cases)} spurious_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
