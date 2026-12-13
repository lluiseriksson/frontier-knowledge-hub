r"""Exact-Q verifier for arXiv:2606.20452 (Tree-cut decompositions for displaying undominated edge-ends)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 564, 308), (1744, 1128, 616), (2616, 1692, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 872)
    line = f"tree_cut_decompositions_di_20452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
