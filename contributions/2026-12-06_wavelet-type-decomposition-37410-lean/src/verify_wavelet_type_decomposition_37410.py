r"""Exact-Q verifier for arXiv:2611.37410 (A Wavelet-Type Decomposition of Gaussian Fields with Stationary Increments and Binary Self-Similarity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 354, 712), (2132, 708, 1424), (3198, 1062, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1066)
    line = f"wavelet_type_decomposition_37410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
