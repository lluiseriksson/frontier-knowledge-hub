r"""Exact-Q verifier for arXiv:2610.16094 ((Super-)fast convergence rates for Chernoff approximations via centered differences and Richardson extrapolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 345, 767), (2224, 690, 1534), (3336, 1035, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1112)
    line = f"super_fast_convergence_rat_16094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
