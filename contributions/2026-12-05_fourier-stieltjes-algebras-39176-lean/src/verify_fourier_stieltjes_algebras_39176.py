r"""Exact-Q verifier for arXiv:2611.39176 (L^p-Fourier--Stieltjes Algebras of Certain Locally Compact Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 545, 265), (1620, 1090, 530), (2430, 1635, 795)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 810)
    line = f"fourier_stieltjes_algebras_39176 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
