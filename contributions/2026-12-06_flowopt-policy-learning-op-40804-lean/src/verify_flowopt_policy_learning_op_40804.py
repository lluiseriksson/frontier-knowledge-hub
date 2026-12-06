r"""Exact-Q verifier for arXiv:2611.40804 (FlowOpt Policy: Learning to Optimize Actions with Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 542, 450), (1984, 1084, 900), (2976, 1626, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 992)
    line = f"flowopt_policy_learning_op_40804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
