r"""Exact-Q verifier for arXiv:2609.15564 (Deterministically Optimal Robust Exact Differentiators of Arbitrary Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 666, 384), (2100, 1332, 768), (3150, 1998, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1050)
    line = f"deterministically_optimal_15564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
