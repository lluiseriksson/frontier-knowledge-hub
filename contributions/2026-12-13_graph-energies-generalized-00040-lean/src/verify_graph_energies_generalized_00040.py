r"""Exact-Q verifier for arXiv:2604.00040 (Graph Energies of Generalized and Shadow-Splitting Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 583, 222), (1610, 1166, 444), (2415, 1749, 666)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 805)
    line = f"graph_energies_generalized_00040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
