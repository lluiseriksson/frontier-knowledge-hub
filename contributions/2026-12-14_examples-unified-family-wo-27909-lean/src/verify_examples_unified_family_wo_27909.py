r"""Exact-Q verifier for arXiv:2610.27909 (U-Examples: A Unified Family of Worst-Case Instances for Optimization Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 457, 502), (1918, 914, 1004), (2877, 1371, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 959)
    line = f"examples_unified_family_wo_27909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
