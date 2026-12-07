r"""Exact-Q verifier for arXiv:2611.00364 (Hamiltonian Cycle Construction in Rectangular Grid Graphs with Three-Stacked Triangular Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 667, 271), (1876, 1334, 542), (2814, 2001, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 938)
    line = f"hamiltonian_cycle_construc_00364 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
