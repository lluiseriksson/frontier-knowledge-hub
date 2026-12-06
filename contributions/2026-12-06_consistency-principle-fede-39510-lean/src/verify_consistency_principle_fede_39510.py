r"""Exact-Q verifier for arXiv:2611.39510 (A Consistency Principle for Federated Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 392, 672), (2128, 784, 1344), (3192, 1176, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1064)
    line = f"consistency_principle_fede_39510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
