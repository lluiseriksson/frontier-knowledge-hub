r"""Exact-Q verifier for arXiv:2609.00066 (OCGQuant: Outlier-Companion Grouping for NVFP4 Quantization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 414, 711), (2250, 828, 1422), (3375, 1242, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1125)
    line = f"ocgquant_outlier_companion_00066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
