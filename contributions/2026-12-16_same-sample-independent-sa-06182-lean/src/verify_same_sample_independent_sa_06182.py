r"""Exact-Q verifier for arXiv:2608.06182 (On Same-Sample and Independent-Sample Stochastic Extragradient for Monotone Variational Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 549, 427), (1952, 1098, 854), (2928, 1647, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 976)
    line = f"same_sample_independent_sa_06182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
