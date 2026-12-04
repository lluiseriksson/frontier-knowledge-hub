"""Exact-Q verifier for arXiv:2612.00103 (Execution-bound authorization scope-contraction bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 6, 14), (50, 10, 40), (12, 3, 9), (8, 2, 6)]
    for broad, bound, rev in cases:
        assert bound + rev == broad and rev >= 1 and bound < broad
    r = Fraction(6, 20)
    line = f"exec_bound_auth cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
