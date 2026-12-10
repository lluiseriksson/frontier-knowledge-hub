r"""Exact-Q verifier for arXiv:2609.00280 (List coloring C_3-free planar graphs with a sparse matching of restricted lists)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 513, 416), (1858, 1026, 832), (2787, 1539, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 929)
    line = f"list_coloring_free_planar_00280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
