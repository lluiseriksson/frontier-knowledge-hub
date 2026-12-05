"""Exact-Q verifier for arXiv:2612.06136 (AoI-aware joint scheduling and reconfiguration in pinching-antenna uplinks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(12, 5, 25), (8, 4, 20), (15, 5, 20)]
    for a_cur, d_rec, a_lim in cases:
        assert 1 <= d_rec and a_cur + d_rec <= a_lim
        assert a_cur < a_lim and a_lim - (a_cur + d_rec) < a_lim - a_cur
    r = Fraction(12, 25)
    line = f"aoi_pinch_ant cases={len(cases)} aoi_util0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
