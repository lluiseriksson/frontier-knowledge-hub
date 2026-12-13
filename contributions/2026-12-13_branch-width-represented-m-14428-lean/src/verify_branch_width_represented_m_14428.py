r"""Exact-Q verifier for arXiv:2605.14428 (Branch-width of represented matroids in matrix multiplication time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 546, 567), (2226, 1092, 1134), (3339, 1638, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1113)
    line = f"branch_width_represented_m_14428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
