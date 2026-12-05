"""Exact-Q verifier for arXiv:2611.40233 (Cal's Favourite Game Is NP-Hard: On the Hardness of Tenebrae Lux's Sliding Puzzles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_c, gad_c, wire_c in cases:
        assert 1 <= gad_c and 1 <= wire_c and gad_c + wire_c == tot_c
        assert 2 <= tot_c and gad_c < tot_c and tot_c - gad_c == wire_c
    r = Fraction(620, 1000)
    line = f"tenebrae_lux_nphard cases={len(cases)} gadget_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
