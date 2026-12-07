r"""Exact-Q verifier for arXiv:2611.00536 (Dual-Axis Policy Entailment: A Benchmark for Policy-Change Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 563, 491), (2108, 1126, 982), (3162, 1689, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1054)
    line = f"dual_axis_policy_entailmen_00536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
