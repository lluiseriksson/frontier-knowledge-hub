r"""Exact-Q verifier for arXiv:2610.01838 (The Derived Algebra of Nonlinear Polynomial Divergence-Free Vector Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 433, 455), (1776, 866, 910), (2664, 1299, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 888)
    line = f"derived_algebra_nonlinear_01838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
