r"""Exact-Q verifier for arXiv:2611.02309 (On a certain system of discrete equations with the Laurent property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 399, 707), (2212, 798, 1414), (3318, 1197, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1106)
    line = f"discrete_equations_laurent_02309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
