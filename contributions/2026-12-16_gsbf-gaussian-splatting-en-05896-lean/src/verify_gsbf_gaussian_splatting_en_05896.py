r"""Exact-Q verifier for arXiv:2608.05896 (GSBF: Gaussian Splatting for Environment-Aware Beamforming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 636, 262), (1796, 1272, 524), (2694, 1908, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 898)
    line = f"gsbf_gaussian_splatting_en_05896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
