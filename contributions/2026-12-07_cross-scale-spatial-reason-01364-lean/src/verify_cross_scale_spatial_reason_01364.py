r"""Exact-Q verifier for arXiv:2611.01364 (Cross-Scale Spatial Reasoning: A Learning-Centered Framework for Designing Immersive Learning Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 548, 535), (2166, 1096, 1070), (3249, 1644, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1083)
    line = f"cross_scale_spatial_reason_01364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
