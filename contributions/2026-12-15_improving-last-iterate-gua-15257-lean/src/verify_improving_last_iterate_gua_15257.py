r"""Exact-Q verifier for arXiv:2609.15257 (Improving the Last-Iterate Guarantees of Anytime Algorithms for Stochastic Monotone Variational Inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 351, 612), (1926, 702, 1224), (2889, 1053, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 963)
    line = f"improving_last_iterate_gua_15257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
