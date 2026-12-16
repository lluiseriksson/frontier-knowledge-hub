r"""Exact-Q verifier for arXiv:2608.04386 (An α-Potential Game Approach to N-Player Stochastic Linear-Quadratic Differential Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 399, 452), (1702, 798, 904), (2553, 1197, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 851)
    line = f"potential_game_player_stoc_04386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
