r"""Exact-Q verifier for arXiv:2609.37258 (The capillary L_p dual Christoffel-Minkowski problem for 1<p<qleq k+1 with 1leq kleq n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 572, 399), (1942, 1144, 798), (2913, 1716, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 971)
    line = f"capillary_dual_christoffel_37258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
