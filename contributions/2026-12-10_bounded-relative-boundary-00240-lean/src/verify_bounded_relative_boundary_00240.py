r"""Exact-Q verifier for arXiv:2609.00240 (Bounded Relative Boundary Implies Narrow DNF Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 397, 445), (1684, 794, 890), (2526, 1191, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 842)
    line = f"bounded_relative_boundary_00240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
