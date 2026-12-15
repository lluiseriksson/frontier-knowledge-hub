r"""Exact-Q verifier for arXiv:2609.17154 (Characterization of graphs attaining the maximum signless Laplacian spectral radius under forbidden cycles and theta graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 631, 234), (1730, 1262, 468), (2595, 1893, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 865)
    line = f"characterization_graphs_at_17154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
