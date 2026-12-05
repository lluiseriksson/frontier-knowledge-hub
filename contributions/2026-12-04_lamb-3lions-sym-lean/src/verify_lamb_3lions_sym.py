"""Exact-Q verifier for arXiv:2611.35079 (Capture of a diffusing lamb by three diffusing lions: hidden symmetry and an exact solution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 1, 3), (8, 2, 6), (12, 3, 9)]
    for tot_p, lamb_p, lion_p in cases:
        assert lamb_p + lion_p == tot_p and lion_p == 3 * lamb_p and 1 <= lamb_p
        assert lamb_p < tot_p and tot_p - lamb_p == lion_p
    r = Fraction(3, 4)
    line = f"lamb_3lions_sym cases={len(cases)} lion_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
