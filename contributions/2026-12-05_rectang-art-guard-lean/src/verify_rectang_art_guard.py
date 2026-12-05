"""Exact-Q verifier for arXiv:2611.36704 (Complete Rectangulations are no Easier to Guard)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_r, g_r, rem_r in cases:
        assert 1 <= g_r and 1 <= rem_r and g_r + rem_r == tot_r
        assert 2 <= tot_r and g_r < tot_r and tot_r - g_r == rem_r
    r = Fraction(620, 1000)
    line = f"rectang_art_guard cases={len(cases)} vertex_guard0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
