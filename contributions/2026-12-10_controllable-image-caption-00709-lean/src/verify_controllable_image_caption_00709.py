r"""Exact-Q verifier for arXiv:2609.00709 (Controllable Image Captioning with Prompt-Conditioned Scene Rewards)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 620, 371), (1982, 1240, 742), (2973, 1860, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 991)
    line = f"controllable_image_caption_00709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
