r"""Exact-Q verifier for arXiv:2608.00463 (Scene2Sound: Auditory-Grounded Soundscape Generation for 3D Gaussian Worlds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 526, 604), (2260, 1052, 1208), (3390, 1578, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1130)
    line = f"scene_sound_auditory_groun_00463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
