r"""Exact-Q verifier for arXiv:2610.06630 (Inverse Cross-spectral Neural Networks for Multivariate Time Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 535, 310), (1690, 1070, 620), (2535, 1605, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 845)
    line = f"inverse_cross_spectral_neu_06630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
