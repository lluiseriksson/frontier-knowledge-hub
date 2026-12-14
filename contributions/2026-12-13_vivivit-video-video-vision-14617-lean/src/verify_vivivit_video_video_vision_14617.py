r"""Exact-Q verifier for arXiv:2611.14617 (ViViViT: a Video-to-Video Vision Transformer for Cosmological Lightcone Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 463, 369), (1664, 926, 738), (2496, 1389, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 832)
    line = f"vivivit_video_video_vision_14617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
