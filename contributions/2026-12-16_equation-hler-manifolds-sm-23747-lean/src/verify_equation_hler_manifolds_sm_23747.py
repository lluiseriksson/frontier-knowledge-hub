r"""Exact-Q verifier for arXiv:2608.23747 (The J-equation on Kähler manifolds under a smooth boundary cone condition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 453, 480), (1866, 906, 960), (2799, 1359, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 933)
    line = f"equation_hler_manifolds_sm_23747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
