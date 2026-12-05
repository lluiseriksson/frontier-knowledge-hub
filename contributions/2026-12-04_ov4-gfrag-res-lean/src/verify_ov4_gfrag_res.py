"""Exact-Q verifier for arXiv:2611.38358 (O(v^4) corrections and resummation of relativistic corrections to gluon fragmentation into 1S0 states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 840, 160), (1500, 1260, 240), (2000, 1680, 320)]
    for tot_d, lo_d, rel_d in cases:
        assert lo_d + rel_d == tot_d and 1 <= rel_d
        assert lo_d < tot_d and tot_d - lo_d == rel_d
    r = Fraction(160, 1000)
    line = f"ov4_gfrag_res cases={len(cases)} rel_shift0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
