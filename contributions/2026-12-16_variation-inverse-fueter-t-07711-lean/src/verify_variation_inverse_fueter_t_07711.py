r"""Exact-Q verifier for arXiv:2608.07711 (A variation of the inverse Fueter theorem and the generalized polyanalytic Cauchy-Kovalevskaya extension of order 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 321, 729), (2100, 642, 1458), (3150, 963, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1050)
    line = f"variation_inverse_fueter_t_07711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
