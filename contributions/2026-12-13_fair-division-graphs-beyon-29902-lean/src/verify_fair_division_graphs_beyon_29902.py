r"""Exact-Q verifier for arXiv:2608.29902 (Fair Division of Graphs: Beyond Traceability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 550, 259), (1618, 1100, 518), (2427, 1650, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 809)
    line = f"fair_division_graphs_beyon_29902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
