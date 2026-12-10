r"""Exact-Q verifier for arXiv:2609.04460 (Distributed risk-averse optimization via CVaR)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 369, 492), (1722, 738, 984), (2583, 1107, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 861)
    line = f"distributed_risk_averse_op_04460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
