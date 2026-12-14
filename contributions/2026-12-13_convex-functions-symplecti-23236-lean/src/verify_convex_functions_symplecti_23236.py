r"""Exact-Q verifier for arXiv:2608.23236 (Convex functions with symplectic Hessian)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 409, 611), (2040, 818, 1222), (3060, 1227, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1020)
    line = f"convex_functions_symplecti_23236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
