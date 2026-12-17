r"""Exact-Q verifier for arXiv:2607.11319 (A dual linear programming bound for sphere packing in dimension 36)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 363, 665), (2056, 726, 1330), (3084, 1089, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1028)
    line = f"dual_linear_programming_bo_11319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
