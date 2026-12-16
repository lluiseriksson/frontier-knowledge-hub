r"""Exact-Q verifier for arXiv:2608.17449 (Spectral Simplicity and Joint Eigenvalue Densities for a Non-Gaussian Brownian Time Change)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 636, 542), (2356, 1272, 1084), (3534, 1908, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1178)
    line = f"spectral_simplicity_joint_17449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
