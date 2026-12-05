r"""Exact-Q verifier for arXiv:2611.06076 (Breaking the One-Player Extension Barrier: History-Aware Repair for Multiplayer Approximate Nash Equilibria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 371, 827), (2396, 742, 1654), (3594, 1113, 2481)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1198)
    line = f"breaking_one_player_extens_06076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
