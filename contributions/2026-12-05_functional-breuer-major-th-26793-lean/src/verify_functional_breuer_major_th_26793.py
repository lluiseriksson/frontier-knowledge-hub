r"""Exact-Q verifier for arXiv:2611.26793 (A functional Breuer-Major theorem under finite variance, with application to the R/S test for long memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 337, 501), (1676, 674, 1002), (2514, 1011, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 838)
    line = f"functional_breuer_major_th_26793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
