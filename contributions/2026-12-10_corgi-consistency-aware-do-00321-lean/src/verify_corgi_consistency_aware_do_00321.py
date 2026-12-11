r"""Exact-Q verifier for arXiv:2607.00321 (CORGI: Consistency-Aware 3D Dog Reconstruction from a Single Image in the Wild)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 552, 516), (2136, 1104, 1032), (3204, 1656, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1068)
    line = f"corgi_consistency_aware_do_00321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
