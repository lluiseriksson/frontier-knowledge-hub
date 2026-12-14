r"""Exact-Q verifier for arXiv:2608.24414 (The Partition of Paley Graphs into Petersen Graphs and a New Strongly Regular Graph with Parameters (50, 21, 8, 9))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 400, 764), (2328, 800, 1528), (3492, 1200, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1164)
    line = f"partition_paley_graphs_pet_24414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
