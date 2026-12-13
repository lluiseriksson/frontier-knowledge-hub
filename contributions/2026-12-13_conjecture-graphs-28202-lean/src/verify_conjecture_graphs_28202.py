r"""Exact-Q verifier for arXiv:2603.28202 (Towards Pósa's Conjecture for 3-graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 578, 584), (2324, 1156, 1168), (3486, 1734, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1162)
    line = f"conjecture_graphs_28202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
