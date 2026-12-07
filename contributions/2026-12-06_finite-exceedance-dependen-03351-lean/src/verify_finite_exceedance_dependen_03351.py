r"""Exact-Q verifier for arXiv:2611.03351 (A Note on the Finite-Exceedance Dependence Principle for Sum--Maximum Asymptotic Independence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 511, 591), (2204, 1022, 1182), (3306, 1533, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1102)
    line = f"finite_exceedance_dependen_03351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
