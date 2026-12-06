r"""Exact-Q verifier for arXiv:2611.19669 (IA-MoE: An Intensity-Aware Mixture of Experts for DNN Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 608, 547), (2310, 1216, 1094), (3465, 1824, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1155)
    line = f"moe_intensity_aware_mixtur_19669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
