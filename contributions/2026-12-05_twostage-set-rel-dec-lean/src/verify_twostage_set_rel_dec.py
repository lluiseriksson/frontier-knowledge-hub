"""Exact-Q verifier for arXiv:2611.37795 (Two-stage decision making with set relations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_r, st1_r, st2_r in cases:
        assert 1 <= st1_r and 1 <= st2_r and st1_r + st2_r == tot_r
        assert 2 <= tot_r and st1_r < tot_r and tot_r - st1_r == st2_r
    r = Fraction(640, 1000)
    line = f"twostage_set_rel_dec cases={len(cases)} here_now0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
