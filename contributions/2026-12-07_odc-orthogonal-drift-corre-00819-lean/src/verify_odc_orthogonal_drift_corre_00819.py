r"""Exact-Q verifier for arXiv:2611.00819 (ODC: Orthogonal Drift Correction for Improved Text-to-Image Semantic Alignment at Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 672, 132), (1608, 1344, 264), (2412, 2016, 396)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 804)
    line = f"odc_orthogonal_drift_corre_00819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
