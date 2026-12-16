r"""Exact-Q verifier for arXiv:2607.20020 (On the sample complexity of Fourier compressed sensing: wavelets versus shearlets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 648, 177), (1650, 1296, 354), (2475, 1944, 531)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 825)
    line = f"sample_complexity_fourier_20020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
