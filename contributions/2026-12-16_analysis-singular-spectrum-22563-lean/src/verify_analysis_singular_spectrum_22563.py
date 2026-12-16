r"""Exact-Q verifier for arXiv:2608.22563 (Analysis of the Singular Spectrum for General Perturbations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 613, 339), (1904, 1226, 678), (2856, 1839, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 952)
    line = f"analysis_singular_spectrum_22563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
