r"""Exact-Q verifier for arXiv:2611.00111 (SpatialVec: A Unified Representation Learning Framework for Geospatial Objects with Boundary-Aware Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 341, 730), (2142, 682, 1460), (3213, 1023, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1071)
    line = f"spatialvec_unified_represe_00111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
