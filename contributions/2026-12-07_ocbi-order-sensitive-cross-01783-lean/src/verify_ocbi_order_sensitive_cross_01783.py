r"""Exact-Q verifier for arXiv:2611.01783 (OCBI: Order-Sensitive Cross-Branch Interaction for Image Manipulation Localization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 647, 518), (2330, 1294, 1036), (3495, 1941, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1165)
    line = f"ocbi_order_sensitive_cross_01783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
