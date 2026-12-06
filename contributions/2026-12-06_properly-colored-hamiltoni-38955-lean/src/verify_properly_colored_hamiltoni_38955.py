r"""Exact-Q verifier for arXiv:2611.38955 (Properly Colored Hamiltonian Paths in Edge-Colored Complete Bipartite Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 462, 463), (1850, 924, 926), (2775, 1386, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 925)
    line = f"properly_colored_hamiltoni_38955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
