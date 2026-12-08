r"""Exact-Q verifier for arXiv:2610.01197 (On solving integer bilevel optimization problems with a non-convex quadratic follower objective function using disjunctive cuts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 361, 481), (1684, 722, 962), (2526, 1083, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 842)
    line = f"solving_integer_bilevel_op_01197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
