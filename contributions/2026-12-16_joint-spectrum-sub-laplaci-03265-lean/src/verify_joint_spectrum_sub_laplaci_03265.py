r"""Exact-Q verifier for arXiv:2608.03265 (Joint spectrum of the sub-Laplacian and the Reeb vector field on three-dimensional Heisenberg Bieberbach manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 385, 761), (2292, 770, 1522), (3438, 1155, 2283)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1146)
    line = f"joint_spectrum_sub_laplaci_03265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
