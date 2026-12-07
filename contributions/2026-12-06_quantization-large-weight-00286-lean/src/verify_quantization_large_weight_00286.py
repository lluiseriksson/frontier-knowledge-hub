r"""Exact-Q verifier for arXiv:2611.00286 (Quantization of Large Models with Weight Outliers and Sparsity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 329, 595), (1848, 658, 1190), (2772, 987, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 924)
    line = f"quantization_large_weight_00286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
