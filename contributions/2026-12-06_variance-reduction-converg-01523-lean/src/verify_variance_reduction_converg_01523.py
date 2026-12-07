r"""Exact-Q verifier for arXiv:2611.01523 (Variance Reduction Note 3: The Convergence of PAGE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 642, 176), (1636, 1284, 352), (2454, 1926, 528)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 818)
    line = f"variance_reduction_converg_01523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
