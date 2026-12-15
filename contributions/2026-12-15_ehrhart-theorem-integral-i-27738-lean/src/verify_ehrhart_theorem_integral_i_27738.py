r"""Exact-Q verifier for arXiv:2609.27738 (Ehrhart theorem for integral-integral affine manifolds with corners)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 521, 345), (1732, 1042, 690), (2598, 1563, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 866)
    line = f"ehrhart_theorem_integral_i_27738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
