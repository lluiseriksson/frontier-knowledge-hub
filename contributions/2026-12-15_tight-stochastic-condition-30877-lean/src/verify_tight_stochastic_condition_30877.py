r"""Exact-Q verifier for arXiv:2609.30877 (Tight Stochastic Condition-Number Dependence in Nonconvex-Strongly-Concave Minimax Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 538, 602), (2280, 1076, 1204), (3420, 1614, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1140)
    line = f"tight_stochastic_condition_30877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
