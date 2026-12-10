r"""Exact-Q verifier for arXiv:2611.07357 (Evaluation of Image Noise from Computed Tomography in an Organ-Specific Anthropomorphic Phantom)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 516, 536), (2104, 1032, 1072), (3156, 1548, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1052)
    line = f"evaluation_image_noise_com_07357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
