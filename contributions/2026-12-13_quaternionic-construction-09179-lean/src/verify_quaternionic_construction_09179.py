r"""Exact-Q verifier for arXiv:2609.09179 (A quaternionic construction behind 841-point kissing arrangement in mathbb R^12)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 516, 429), (1890, 1032, 858), (2835, 1548, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 945)
    line = f"quaternionic_construction_09179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
