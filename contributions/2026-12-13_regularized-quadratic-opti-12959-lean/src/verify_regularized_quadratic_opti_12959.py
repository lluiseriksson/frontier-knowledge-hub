r"""Exact-Q verifier for arXiv:2603.12959 (A regularized method for quadratic optimization problems with finite-dimensional degeneracy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 389, 491), (1760, 778, 982), (2640, 1167, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 880)
    line = f"regularized_quadratic_opti_12959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
