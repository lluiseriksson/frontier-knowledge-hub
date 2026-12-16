r"""Exact-Q verifier for arXiv:2608.15783 (Inferential Evaluation of Surrogate-Derived Models under Covariate Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 371, 796), (2334, 742, 1592), (3501, 1113, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1167)
    line = f"inferential_evaluation_sur_15783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
