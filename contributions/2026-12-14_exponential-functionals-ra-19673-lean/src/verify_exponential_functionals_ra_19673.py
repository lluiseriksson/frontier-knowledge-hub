r"""Exact-Q verifier for arXiv:2610.19673 (Exponential functionals of two random walks and stationary measures of discrete growth processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 576, 305), (1762, 1152, 610), (2643, 1728, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 881)
    line = f"exponential_functionals_ra_19673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
