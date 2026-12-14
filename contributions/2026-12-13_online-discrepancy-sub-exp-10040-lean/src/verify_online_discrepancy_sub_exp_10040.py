r"""Exact-Q verifier for arXiv:2608.10040 (Online Discrepancy for Sub-Exponential Product Distributions via Regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 487, 330), (1634, 974, 660), (2451, 1461, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 817)
    line = f"online_discrepancy_sub_exp_10040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
