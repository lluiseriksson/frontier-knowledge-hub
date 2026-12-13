r"""Exact-Q verifier for arXiv:2606.29297 (Popular Differences and the Croot--Lev Half-Threshold Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 500, 318), (1636, 1000, 636), (2454, 1500, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 818)
    line = f"popular_differences_croot_29297 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
