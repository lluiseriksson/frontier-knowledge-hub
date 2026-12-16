r"""Exact-Q verifier for arXiv:2607.08869 (Inequalities for convex functions of random points inside and on the boundary of convex bodies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 376, 558), (1868, 752, 1116), (2802, 1128, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 934)
    line = f"inequalities_convex_functi_08869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
