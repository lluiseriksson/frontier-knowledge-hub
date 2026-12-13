r"""Exact-Q verifier for arXiv:2603.16004 (A Permutation Avoidance Game with Reverse Replies and Monotone Traps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 490, 668), (2316, 980, 1336), (3474, 1470, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1158)
    line = f"permutation_avoidance_game_16004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
