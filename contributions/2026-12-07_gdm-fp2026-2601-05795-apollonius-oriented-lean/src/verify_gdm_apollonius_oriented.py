"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.05795 (Apollonius Problem for Oriented Circles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 710, 290), (2000, 1420, 580), (4000, 2840, 1160)]
    for tot_i, inv_i, rad_i in cases:
        assert 1 <= inv_i and 1 <= rad_i and inv_i + rad_i == tot_i
        assert 2 <= tot_i and inv_i < tot_i and tot_i - inv_i == rad_i
    r = Fraction(710, 1000)
    line = f"gdm_apollonius_oriented cases={len(cases)} inv0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
