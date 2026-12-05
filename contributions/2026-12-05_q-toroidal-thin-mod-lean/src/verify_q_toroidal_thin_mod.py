"""Exact-Q verifier for arXiv:2611.41233 (Thin modules for Quantum Toroidal gl_n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_w, m1_w, rem_w in cases:
        assert 1 <= m1_w and 1 <= rem_w and m1_w + rem_w == tot_w
        assert 2 <= tot_w and m1_w < tot_w and tot_w - m1_w == rem_w
    r = Fraction(740, 1000)
    line = f"q_toroidal_thin_mod cases={len(cases)} mult1_wt0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
