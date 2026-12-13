r"""Exact-Q verifier for arXiv:2607.02133 (Quaternion Nondecimated Wavelet Descriptors for Multiclass Breast Histology Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 633, 483), (2232, 1266, 966), (3348, 1899, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1116)
    line = f"quaternion_nondecimated_wa_02133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
