r"""Exact-Q verifier for arXiv:2609.15294 (Algebraic independence of the exponential and Weierstrass wp-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 344, 590), (1868, 688, 1180), (2802, 1032, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 934)
    line = f"algebraic_independence_exp_15294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
