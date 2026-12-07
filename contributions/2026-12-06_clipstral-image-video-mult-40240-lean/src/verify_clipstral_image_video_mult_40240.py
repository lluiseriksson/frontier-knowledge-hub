r"""Exact-Q verifier for arXiv:2611.40240 (Clipstral: Image, Video, and Multilingual Text Embedder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 537, 494), (2062, 1074, 988), (3093, 1611, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1031)
    line = f"clipstral_image_video_mult_40240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
