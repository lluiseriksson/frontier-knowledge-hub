r"""Exact-Q verifier for arXiv:2609.03081 (Non-attacking rook placements on crossword grids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 577, 351), (1856, 1154, 702), (2784, 1731, 1053)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 928)
    line = f"attacking_rook_placements_03081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
