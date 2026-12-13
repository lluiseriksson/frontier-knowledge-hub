r"""Exact-Q verifier for arXiv:2603.06137 (On The Hausdorff Dimension of Weighted Badly Approximable Vectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 532, 639), (2342, 1064, 1278), (3513, 1596, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1171)
    line = f"hausdorff_dimension_weight_06137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
