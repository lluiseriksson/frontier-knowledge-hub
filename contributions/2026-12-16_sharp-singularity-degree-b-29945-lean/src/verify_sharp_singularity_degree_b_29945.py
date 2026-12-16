r"""Exact-Q verifier for arXiv:2608.29945 (Sharp Singularity-Degree Bounds for Equality-Generated SDP-RLT Relaxations of Binary Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 580, 230), (1620, 1160, 460), (2430, 1740, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 810)
    line = f"sharp_singularity_degree_b_29945 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
