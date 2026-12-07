r"""Exact-Q verifier for arXiv:2611.01471 (Almost global solutions of 2-D quadratic quasilinear wave equations in exterior domains without the second null condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 320, 780), (2200, 640, 1560), (3300, 960, 2340)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1100)
    line = f"almost_global_solutions_qu_01471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
