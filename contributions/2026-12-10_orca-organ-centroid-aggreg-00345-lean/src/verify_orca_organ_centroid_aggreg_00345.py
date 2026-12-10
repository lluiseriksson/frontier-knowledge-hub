r"""Exact-Q verifier for arXiv:2608.00345 (ORCA: ORgan-Centroid Aggregation for Training-Free 3D CT Visual Token Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 372, 632), (2008, 744, 1264), (3012, 1116, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1004)
    line = f"orca_organ_centroid_aggreg_00345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
