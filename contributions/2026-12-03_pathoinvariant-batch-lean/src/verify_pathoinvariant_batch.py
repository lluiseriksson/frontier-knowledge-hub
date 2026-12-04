"""Exact-Q verifier for arXiv:2612.00417 (PathoInvariant-PD batch-effect shift cancellation)."""
import hashlib
from fractions import Fraction

def main():
    s1, s2 = Fraction(34, 10), Fraction(19, 10)
    for b_cohort in [Fraction(0, 1), Fraction(25, 10), Fraction(-17, 10)]:
        x1, x2 = s1 + b_cohort, s2 + b_cohort
        assert x1 - x2 == s1 - s2
    line = f"s1-s2={s1 - s2} batch_invariant=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
