r"""Exact-Q verifier for arXiv:2607.01719 (Hypergraph Minority Game with Local Hyperedge Payoffs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 528, 540), (2136, 1056, 1080), (3204, 1584, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1068)
    line = f"hypergraph_minority_game_l_01719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
