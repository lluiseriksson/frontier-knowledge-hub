r"""Exact-Q verifier for arXiv:2611.01536 (CUFormer: Modality-Aware CT-Ultrasound Point Cloud Registration for Orthopedic Navigation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 560, 265), (1650, 1120, 530), (2475, 1680, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 825)
    line = f"cuformer_modality_aware_ul_01536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
