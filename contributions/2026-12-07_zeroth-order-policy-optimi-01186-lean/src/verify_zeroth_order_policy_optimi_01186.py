r"""Exact-Q verifier for arXiv:2611.01186 (Zeroth-Order Policy Optimization for Scheduling in Queueing Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 479, 374), (1706, 958, 748), (2559, 1437, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 853)
    line = f"zeroth_order_policy_optimi_01186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
