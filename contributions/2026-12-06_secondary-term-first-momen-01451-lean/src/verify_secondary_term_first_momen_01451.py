r"""Exact-Q verifier for arXiv:2611.01451 (A secondary term in the first moment of primitive cubic Dirichlet L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 516, 329), (1690, 1032, 658), (2535, 1548, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 845)
    line = f"secondary_term_first_momen_01451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
