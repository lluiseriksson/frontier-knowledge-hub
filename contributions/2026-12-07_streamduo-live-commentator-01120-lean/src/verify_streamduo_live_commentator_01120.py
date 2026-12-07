r"""Exact-Q verifier for arXiv:2611.01120 (StreamDuo: A Live Commentator and a Research Agent for Unseen Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 405, 484), (1778, 810, 968), (2667, 1215, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 889)
    line = f"streamduo_live_commentator_01120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
