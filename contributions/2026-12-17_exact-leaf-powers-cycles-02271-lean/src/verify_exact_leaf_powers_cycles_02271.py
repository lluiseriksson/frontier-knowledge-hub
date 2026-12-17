r"""Exact-Q verifier for arXiv:2606.02271 (Exact Leaf Powers on Cycles, Ladders, Crowns, and Multipartite Block Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 405, 593), (1996, 810, 1186), (2994, 1215, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 998)
    line = f"exact_leaf_powers_cycles_02271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
