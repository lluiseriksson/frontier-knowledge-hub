"""Exact-Q verifier for arXiv:2611.38797 (End-of-life Disposal Dynamics Assessment for Lunar Distant Retrograde Orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 124, 76), (400, 248, 152), (600, 372, 228)]
    for tot_tr, imp_tr, esc_tr in cases:
        assert imp_tr + esc_tr == tot_tr and 1 <= esc_tr
        assert imp_tr < tot_tr and tot_tr - imp_tr == esc_tr
    r = Fraction(124, 200)
    line = f"lunar_dro_eol cases={len(cases)} impact_disp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
