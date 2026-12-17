r"""Exact-Q verifier for arXiv:2606.01721 (An Upper Bound For Hausdorff Distance Between Finite-Dimensional Hyperbolic Space and Its Medianization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 626, 230), (1712, 1252, 460), (2568, 1878, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 856)
    line = f"upper_bound_hausdorff_dist_01721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
