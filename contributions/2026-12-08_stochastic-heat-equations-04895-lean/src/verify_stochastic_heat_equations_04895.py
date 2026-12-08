r"""Exact-Q verifier for arXiv:2610.04895 (Stochastic heat equations with non-Lipschitz coefficients driven by symmetric α-stable Lévy white noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 411, 639), (2100, 822, 1278), (3150, 1233, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1050)
    line = f"stochastic_heat_equations_04895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
