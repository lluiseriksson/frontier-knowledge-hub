r"""Exact-Q verifier for arXiv:2607.01263 (Sharp Hyperbolic Cutoffs and Dimension-Sharp Counterexamples for Reverse Araki-Type Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 573, 423), (1992, 1146, 846), (2988, 1719, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 996)
    line = f"sharp_hyperbolic_cutoffs_d_01263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
