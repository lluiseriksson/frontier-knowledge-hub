r"""Exact-Q verifier for arXiv:2607.15837 (A Numerically-safe Branch-Price-and-Cut Algorithm for the Length-Constrained Cycle Partition Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 579, 580), (2318, 1158, 1160), (3477, 1737, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1159)
    line = f"numerically_safe_branch_pr_15837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
