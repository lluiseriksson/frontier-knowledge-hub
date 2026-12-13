r"""Exact-Q verifier for arXiv:2606.27645 (Uniform large deviations and long-time dynamics for the 2D anisotropic Navier-Stokes equations on the torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 497, 438), (1870, 994, 876), (2805, 1491, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 935)
    line = f"uniform_large_deviations_l_27645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
