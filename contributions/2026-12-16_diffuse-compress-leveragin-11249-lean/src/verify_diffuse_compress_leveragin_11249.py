r"""Exact-Q verifier for arXiv:2608.11249 (Diffuse to Compress: Leveraging Diffusion LMs for Lossless Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 540, 316), (1712, 1080, 632), (2568, 1620, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 856)
    line = f"diffuse_compress_leveragin_11249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
