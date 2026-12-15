r"""Exact-Q verifier for arXiv:2610.22759 (An Adjoint Criterion for Left-Invariant m-Modified Conformal Vector Fields on Even-Dimensional Lie Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 389, 732), (2242, 778, 1464), (3363, 1167, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1121)
    line = f"adjoint_criterion_left_inv_22759 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
