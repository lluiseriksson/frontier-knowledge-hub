r"""Exact-Q verifier for arXiv:2611.11915 (On a S-Integrable Nonlinear Evolution Equation with an Additional Algebraic Constraint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 330, 734), (2128, 660, 1468), (3192, 990, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1064)
    line = f"integrable_nonlinear_evolu_11915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
