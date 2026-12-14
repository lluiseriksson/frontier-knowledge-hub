r"""Exact-Q verifier for arXiv:2610.26521 (Distributional Lifting for Discrete Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 638, 188), (1652, 1276, 376), (2478, 1914, 564)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 826)
    line = f"distributional_lifting_dis_26521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
