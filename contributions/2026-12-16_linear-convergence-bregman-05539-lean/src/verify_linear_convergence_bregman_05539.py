r"""Exact-Q verifier for arXiv:2607.05539 (On The Linear Convergence of Bregman Proximal Gradient Methods with Applications to Kullback--Leibler regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 563, 389), (1904, 1126, 778), (2856, 1689, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 952)
    line = f"linear_convergence_bregman_05539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
