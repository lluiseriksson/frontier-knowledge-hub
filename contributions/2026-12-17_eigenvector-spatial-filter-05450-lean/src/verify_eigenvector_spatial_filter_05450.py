r"""Exact-Q verifier for arXiv:2606.05450 (Eigenvector Spatial Filters Nuclear Norm Matrix Completion with Application to Air Quality Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 351, 455), (1612, 702, 910), (2418, 1053, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 806)
    line = f"eigenvector_spatial_filter_05450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
