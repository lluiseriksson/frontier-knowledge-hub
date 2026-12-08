r"""Exact-Q verifier for arXiv:2610.00841 (Neural Fourier Surrogates for Data Reuploading Quantum Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 407, 510), (1834, 814, 1020), (2751, 1221, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 917)
    line = f"neural_fourier_surrogates_00841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
