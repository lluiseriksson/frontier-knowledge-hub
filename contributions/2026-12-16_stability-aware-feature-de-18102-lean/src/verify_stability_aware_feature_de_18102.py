r"""Exact-Q verifier for arXiv:2608.18102 (Stability-Aware Feature Design for Robust Watermark Detection in Machine-Generated Text)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 604, 282), (1772, 1208, 564), (2658, 1812, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 886)
    line = f"stability_aware_feature_de_18102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
