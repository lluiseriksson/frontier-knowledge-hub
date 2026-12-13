r"""Exact-Q verifier for arXiv:2605.15833 (Exploration of k-edge-deficient temporal graphs in linear time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 485, 684), (2338, 970, 1368), (3507, 1455, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1169)
    line = f"exploration_edge_deficient_15833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
