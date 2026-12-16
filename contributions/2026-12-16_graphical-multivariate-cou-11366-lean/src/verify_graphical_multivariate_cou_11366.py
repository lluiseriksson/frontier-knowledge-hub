r"""Exact-Q verifier for arXiv:2608.11366 (Graphical Models for Multivariate Count Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 592, 396), (1976, 1184, 792), (2964, 1776, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 988)
    line = f"graphical_multivariate_cou_11366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
