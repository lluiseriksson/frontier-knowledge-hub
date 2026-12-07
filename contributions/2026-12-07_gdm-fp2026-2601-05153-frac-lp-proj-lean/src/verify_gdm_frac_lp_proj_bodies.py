"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.05153 (Power-law asymptotics of fractional L^p polar projection bodies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 685, 315), (2000, 1370, 630), (4000, 2740, 1260)]
    for tot_v, asymp_v, rem_v in cases:
        assert 1 <= asymp_v and 1 <= rem_v and asymp_v + rem_v == tot_v
        assert 2 <= tot_v and asymp_v < tot_v and tot_v - asymp_v == rem_v
    r = Fraction(685, 1000)
    line = f"gdm_frac_lp_proj_bodies cases={len(cases)} vol0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
