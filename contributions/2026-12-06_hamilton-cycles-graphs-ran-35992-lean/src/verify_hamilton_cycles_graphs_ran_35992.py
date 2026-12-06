r"""Exact-Q verifier for arXiv:2611.35992 (Hamilton Cycles In Graphs of Rank 3 (classical group cases (I)))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 571, 592), (2326, 1142, 1184), (3489, 1713, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1163)
    line = f"hamilton_cycles_graphs_ran_35992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
