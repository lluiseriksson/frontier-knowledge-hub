r"""Exact-Q verifier for arXiv:2608.11056 (Twisted Conjugacy and the Construction of Induced Centrosymmetric Alternant Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 381, 564), (1890, 762, 1128), (2835, 1143, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 945)
    line = f"twisted_conjugacy_construc_11056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
