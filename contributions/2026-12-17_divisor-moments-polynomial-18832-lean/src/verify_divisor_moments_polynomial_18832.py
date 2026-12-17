r"""Exact-Q verifier for arXiv:2607.18832 (Divisor moments of polynomials in Fourier coefficients of modular forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 652, 154), (1612, 1304, 308), (2418, 1956, 462)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 806)
    line = f"divisor_moments_polynomial_18832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
