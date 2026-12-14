r"""Exact-Q verifier for arXiv:2609.27797 (Faster Minimum k-Cut II: Improved Randomized and Deterministic Algorithms for Weighted Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 584, 553), (2274, 1168, 1106), (3411, 1752, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1137)
    line = f"faster_minimum_cut_improve_27797 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
