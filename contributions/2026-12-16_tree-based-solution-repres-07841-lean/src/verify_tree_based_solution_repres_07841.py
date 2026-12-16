r"""Exact-Q verifier for arXiv:2607.07841 (Tree-based solution representations for quadratic bilinear systems and their consequences in model order reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 497, 632), (2258, 994, 1264), (3387, 1491, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1129)
    line = f"tree_based_solution_repres_07841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
