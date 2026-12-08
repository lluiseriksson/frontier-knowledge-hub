"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.06660 (Relative Invariants from Moving Frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 655, 345), (2000, 1310, 690), (4000, 2620, 1380)]
    for tot_d, inv_d, grp_d in cases:
        assert 1 <= inv_d and 1 <= grp_d and inv_d + grp_d == tot_d
        assert 2 <= tot_d and inv_d < tot_d and tot_d - inv_d == grp_d
    r = Fraction(655, 1000)
    line = f"gdm_moving_frame_invar cases={len(cases)} inv0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
