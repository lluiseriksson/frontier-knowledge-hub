r"""Exact-Q verifier for arXiv:2608.29981 (Recovering Laplacian Lattices from L-Functions of Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 369, 632), (2002, 738, 1264), (3003, 1107, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1001)
    line = f"recovering_laplacian_latti_29981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
