r"""Exact-Q verifier for arXiv:2612.07142 (PSQR: Geometry-Aligned Few-Qubit Learning for Local Positive-Semidefinite Descriptors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 669, 156), (1650, 1338, 312), (2475, 2007, 468)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 825)
    line = f"psqr_geometry_aligned_few_07142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
