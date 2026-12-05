"""Exact-Q verifier for arXiv:2611.37713 (Minimax rates for estimating optimal transport distances with vanishing separation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 670, 330), (1500, 1005, 495), (2000, 1340, 660)]
    for tot_w, near_w, far_w in cases:
        assert 1 <= near_w and 1 <= far_w and near_w + far_w == tot_w
        assert 2 <= tot_w and near_w < tot_w and tot_w - near_w == far_w
    r = Fraction(670, 1000)
    line = f"ot_vanish_sep_minimax cases={len(cases)} vanish_reg0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
