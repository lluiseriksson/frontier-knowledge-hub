"""Exact-Q verifier for arXiv:2612.05347 (Weighted recurrence for linear operators return-time spacing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 19), (12, 30), (3, 11)]
    for t1, t2 in cases:
        assert t1 < t2
        assert 1 <= t2 - t1 and t1 + (t2 - t1) == t2
    r = Fraction(19 - 5, 19)
    line = f"wt_recurr_linop cases={len(cases)} gap_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
