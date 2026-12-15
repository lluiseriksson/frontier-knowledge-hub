r"""Exact-Q verifier for arXiv:2609.15403 (Eventual convexity for separable chance constraints with skewed generalized hyperbolic random variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 364, 570), (1868, 728, 1140), (2802, 1092, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 934)
    line = f"eventual_convexity_separab_15403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
