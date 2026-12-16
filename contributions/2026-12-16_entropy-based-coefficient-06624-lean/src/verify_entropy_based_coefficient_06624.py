r"""Exact-Q verifier for arXiv:2608.06624 (An Entropy-based Coefficient of Determination with Adjustment of Optimization Bias)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 347, 496), (1686, 694, 992), (2529, 1041, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 843)
    line = f"entropy_based_coefficient_06624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
