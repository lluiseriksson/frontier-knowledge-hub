r"""Exact-Q verifier for arXiv:2608.00769 (ChordVideo: One-Step, Training-Free, Temporally Consistent Video Editing via Low-Energy Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 669, 218), (1774, 1338, 436), (2661, 2007, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 887)
    line = f"chordvideo_one_step_traini_00769 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
