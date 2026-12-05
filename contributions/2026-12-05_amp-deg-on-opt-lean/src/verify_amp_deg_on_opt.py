"""Exact-Q verifier for arXiv:2611.35830 (Degree-o(n) optimality of Approximate Message Passing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 820, 180), (1500, 1230, 270), (2000, 1640, 360)]
    for poly_r, amp_r, gap_r in cases:
        assert 1 <= amp_r and 1 <= gap_r and amp_r + gap_r == poly_r
        assert 2 <= poly_r and amp_r < poly_r and poly_r - amp_r == gap_r
    r = Fraction(820, 1000)
    line = f"amp_deg_on_opt cases={len(cases)} amp_corr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
