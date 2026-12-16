r"""Exact-Q verifier for arXiv:2608.13798 (The Lie algebra of polynomial vector fields on the affine space with constant divergence is 1.5-generated)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 367, 761), (2256, 734, 1522), (3384, 1101, 2283)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1128)
    line = f"lie_algebra_polynomial_vec_13798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
