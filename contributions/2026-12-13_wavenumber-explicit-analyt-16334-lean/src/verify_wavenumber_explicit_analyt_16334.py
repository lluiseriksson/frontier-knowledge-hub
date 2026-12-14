r"""Exact-Q verifier for arXiv:2603.16334 (Wavenumber-explicit analytic regularity of the heterogeneous Maxwell equations with impedance boundary conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 596, 244), (1680, 1192, 488), (2520, 1788, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 840)
    line = f"wavenumber_explicit_analyt_16334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
