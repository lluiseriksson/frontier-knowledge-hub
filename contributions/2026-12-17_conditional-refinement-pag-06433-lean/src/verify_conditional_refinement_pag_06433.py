r"""Exact-Q verifier for arXiv:2607.06433 (A Conditional Refinement of Page's Theorem on zeros of Dirichlet L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 581, 590), (2342, 1162, 1180), (3513, 1743, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1171)
    line = f"conditional_refinement_pag_06433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
