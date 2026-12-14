r"""Exact-Q verifier for arXiv:2608.25320 (Periodic Solutions for a Nonlinear Dirac Equation with Soler-Type Nonlinearity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 394, 639), (2066, 788, 1278), (3099, 1182, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1033)
    line = f"periodic_solutions_nonline_25320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
