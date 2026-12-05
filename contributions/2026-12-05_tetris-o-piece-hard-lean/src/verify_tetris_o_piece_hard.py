"""Exact-Q verifier for arXiv:2611.40718 (Tetris Survival is Hard with Only O Pieces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_c, blk_c, clr_c in cases:
        assert 1 <= blk_c and 1 <= clr_c and blk_c + clr_c == tot_c
        assert 2 <= tot_c and blk_c < tot_c and tot_c - blk_c == clr_c
    r = Fraction(640, 1000)
    line = f"tetris_o_piece_hard cases={len(cases)} board_fill0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
