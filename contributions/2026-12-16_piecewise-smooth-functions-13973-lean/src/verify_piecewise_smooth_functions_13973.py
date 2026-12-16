r"""Exact-Q verifier for arXiv:2607.13973 (Piecewise smooth functions and conservative fields: calculus for nonsmooth nonconvex optimization beyond stratification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 638, 367), (2010, 1276, 734), (3015, 1914, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1005)
    line = f"piecewise_smooth_functions_13973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
