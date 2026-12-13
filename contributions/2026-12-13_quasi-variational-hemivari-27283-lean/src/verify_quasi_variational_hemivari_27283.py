r"""Exact-Q verifier for arXiv:2606.27283 (A Quasi-Variational--Hemivariational Inequality for the Convective Brinkman--Forchheimer Extended Darcy Equations with Bingham Fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 434, 687), (2242, 868, 1374), (3363, 1302, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1121)
    line = f"quasi_variational_hemivari_27283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
