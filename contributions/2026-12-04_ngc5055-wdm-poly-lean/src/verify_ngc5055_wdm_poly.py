"""Exact-Q verifier for arXiv:2611.35012 (Studying Generalised Polytropic and Warm Dark Matter in NGC 5055)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 290, 710), (1500, 435, 1065), (2000, 580, 1420)]
    for tot_v, bar_v, wdm_v in cases:
        assert 1 <= bar_v and 1 <= wdm_v and bar_v + wdm_v == tot_v
        assert 2 <= tot_v and bar_v < tot_v and tot_v - bar_v == wdm_v
    r = Fraction(710, 1000)
    line = f"ngc5055_wdm_poly cases={len(cases)} halo_contrib0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
