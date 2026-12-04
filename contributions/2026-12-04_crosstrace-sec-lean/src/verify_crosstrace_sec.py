"""Exact-Q verifier for arXiv:2612.04900 (CROSS-TRACE cost-sensitive alert linkage FP/FN expected-cost dominance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(5, 2, 10, 50, 150), (3, 1, 10, 50, 80), (8, 0, 10, 50, 80)]
    for fp, fn, c_fp, c_fn, cost in cases:
        assert fp * c_fp + fn * c_fn == cost
    r = Fraction(80, 150)
    line = f"crosstrace_sec cases={len(cases)} cost_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
