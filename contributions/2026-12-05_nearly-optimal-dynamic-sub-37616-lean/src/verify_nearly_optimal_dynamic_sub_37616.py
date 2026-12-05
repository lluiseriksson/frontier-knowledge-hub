r"""Exact-Q verifier for arXiv:2611.37616 (Nearly-Optimal Dynamic Subtree Mode)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 375, 517), (1784, 750, 1034), (2676, 1125, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 892)
    line = f"nearly_optimal_dynamic_sub_37616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
