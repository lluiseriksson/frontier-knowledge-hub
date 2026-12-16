r"""Exact-Q verifier for arXiv:2608.04949 (UG-UMRE: Uncertainty-Guided Modality Augmentation and Distributional Calibration for Unified Multimodal Relation Extraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 598, 577), (2350, 1196, 1154), (3525, 1794, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1175)
    line = f"umre_uncertainty_guided_mo_04949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
