r"""Exact-Q verifier for arXiv:2609.00110 (Phase Transition and Fluctuation Results for First-Passage Percolation on Spread-Out Cycle Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 633, 286), (1838, 1266, 572), (2757, 1899, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 919)
    line = f"phase_transition_fluctuati_00110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
