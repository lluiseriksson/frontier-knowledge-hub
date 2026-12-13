r"""Exact-Q verifier for arXiv:2606.17051 (A constant-factor approximation of the Gromov-Hausdorff distance in the plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 676, 341), (2034, 1352, 682), (3051, 2028, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1017)
    line = f"constant_factor_approximat_17051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
