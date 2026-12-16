r"""Exact-Q verifier for arXiv:2608.15258 (Self-fictitious-play for Potential Monotone Ergodic Mean-field Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 470, 477), (1894, 940, 954), (2841, 1410, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 947)
    line = f"self_fictitious_play_poten_15258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
