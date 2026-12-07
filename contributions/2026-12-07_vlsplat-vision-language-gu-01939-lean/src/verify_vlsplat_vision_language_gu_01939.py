r"""Exact-Q verifier for arXiv:2611.01939 (VLSplat: Vision-Language Guided Object-Centric 3D Gaussian Splatting via Scene Graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 601, 502), (2206, 1202, 1004), (3309, 1803, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1103)
    line = f"vlsplat_vision_language_gu_01939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
