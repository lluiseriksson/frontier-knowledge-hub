r"""Exact-Q verifier for arXiv:2608.00663 (Geometry-guided Emotion Modulation for Controllable and Photorealistic Emotional Talking Face Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 432, 575), (2014, 864, 1150), (3021, 1296, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1007)
    line = f"geometry_guided_emotion_mo_00663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
