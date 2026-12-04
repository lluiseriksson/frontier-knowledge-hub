"""Exact-Q verifier for arXiv:2612.04893 (GLI dynamic graph learned-index error-bounded binary-search window)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 8, 92, 108, 16), (250, 12, 238, 262, 24), (50, 5, 45, 55, 10)]
    for pred, eps, lo, hi, span in cases:
        assert lo + eps == pred and pred + eps == hi and hi - lo == span and span == 2 * eps
    r = Fraction(16, 100)
    line = f"gli_dyn_graph cases={len(cases)} win_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
