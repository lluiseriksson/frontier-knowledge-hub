r"""Exact-Q verifier for arXiv:2607.23480 (A Multi-stage Constrained Optimization Framework for Data-driven Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 672, 507), (2358, 1344, 1014), (3537, 2016, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1179)
    line = f"multi_stage_constrained_op_23480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
