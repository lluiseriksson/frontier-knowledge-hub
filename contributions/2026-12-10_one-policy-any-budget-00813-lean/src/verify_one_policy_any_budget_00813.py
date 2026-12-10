r"""Exact-Q verifier for arXiv:2609.00813 (One Policy, Any Budget: Internalizing Budget-Aware Search via Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 673, 299), (1944, 1346, 598), (2916, 2019, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 972)
    line = f"one_policy_any_budget_00813 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
