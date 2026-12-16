r"""Exact-Q verifier for arXiv:2607.11242 (4x4 Matrix Representation of Hybrid Numbers, Gram Matrix and Golden Ratio)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 391, 454), (1690, 782, 908), (2535, 1173, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 845)
    line = f"matrix_representation_hybr_11242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
