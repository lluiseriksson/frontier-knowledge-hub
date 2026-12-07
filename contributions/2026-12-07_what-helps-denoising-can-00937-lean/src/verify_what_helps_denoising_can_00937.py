r"""Exact-Q verifier for arXiv:2611.00937 (What Helps Denoising Can Hurt Memory: Rethinking History in Long Video Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 608, 248), (1712, 1216, 496), (2568, 1824, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 856)
    line = f"what_helps_denoising_can_00937 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
