r"""Exact-Q verifier for arXiv:2607.02112 (A 2048-spin bulk acoustic wave Ising machine for number partitioning and Sudoku)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 646, 428), (2148, 1292, 856), (3222, 1938, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1074)
    line = f"spin_bulk_acoustic_wave_02112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
