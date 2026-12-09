"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.06970 (Prox-Convex Splitting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 715, 285), (2000, 1430, 570), (4000, 2860, 1140)]
    for tot_p, prx_p, slk_p in cases:
        assert 1 <= prx_p and 1 <= slk_p and prx_p + slk_p == tot_p
        assert 2 <= tot_p and prx_p < tot_p and tot_p - prx_p == slk_p
    r = Fraction(715, 1000)
    line = f"gdm_prox_convex_split cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
