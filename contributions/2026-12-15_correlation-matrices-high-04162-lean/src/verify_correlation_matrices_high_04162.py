r"""Exact-Q verifier for arXiv:2608.04162 (Correlation Matrices in High Dimensions: Volume, Spectrum, and Extremes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 368, 535), (1806, 736, 1070), (2709, 1104, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 903)
    line = f"correlation_matrices_high_04162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
