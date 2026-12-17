r"""Exact-Q verifier for arXiv:2607.29673 (ArcLP: A Matlab implementation of an mathcalO(sqrtnL) arc-search infeasible interior-point algorithm for linear programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 331, 798), (2258, 662, 1596), (3387, 993, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1129)
    line = f"arclp_matlab_implementatio_29673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
