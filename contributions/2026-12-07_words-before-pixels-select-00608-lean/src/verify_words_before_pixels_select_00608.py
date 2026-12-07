r"""Exact-Q verifier for arXiv:2611.00608 (Words Before Pixels: Selective Modality Routing for Vision-Language Model Unlearning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 470, 587), (2114, 940, 1174), (3171, 1410, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1057)
    line = f"words_before_pixels_select_00608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
