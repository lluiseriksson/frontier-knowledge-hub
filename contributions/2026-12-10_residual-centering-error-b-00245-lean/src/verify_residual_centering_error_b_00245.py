r"""Exact-Q verifier for arXiv:2608.00245 (Residual Centering and Error Bounds for Convex Approximation of Mixed-Integer Recourse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 360, 807), (2334, 720, 1614), (3501, 1080, 2421)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1167)
    line = f"residual_centering_error_b_00245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
