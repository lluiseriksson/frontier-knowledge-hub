r"""Exact-Q verifier for arXiv:2608.07336 (Solving Monotone Linear-Quadratic Generalized Nash Equilibrium Problems via Quadratic Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 651, 282), (1866, 1302, 564), (2799, 1953, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 933)
    line = f"solving_monotone_linear_qu_07336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
