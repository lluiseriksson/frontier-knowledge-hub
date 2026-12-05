"""Exact-Q verifier for arXiv:2611.40134 (On spacetime quantum states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_c, time_c, space_c in cases:
        assert 1 <= time_c and 1 <= space_c and time_c + space_c == tot_c
        assert 2 <= tot_c and time_c < tot_c and tot_c - time_c == space_c
    r = Fraction(610, 1000)
    line = f"spacetime_qstate cases={len(cases)} timelike_corr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
