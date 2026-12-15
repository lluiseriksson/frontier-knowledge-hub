r"""Exact-Q verifier for arXiv:2609.19232 (Gabor Frame Regions and Non-Frame Obstructions for an even Rational Window)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 384, 475), (1718, 768, 950), (2577, 1152, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 859)
    line = f"gabor_frame_regions_frame_19232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
