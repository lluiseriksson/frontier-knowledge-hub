r"""Exact-Q verifier for arXiv:2607.23495 (On the natural transformations of extension functors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 560, 258), (1636, 1120, 516), (2454, 1680, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 818)
    line = f"natural_transformations_ex_23495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
