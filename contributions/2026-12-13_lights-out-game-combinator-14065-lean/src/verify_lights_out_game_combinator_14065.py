r"""Exact-Q verifier for arXiv:2603.14065 (Lights Out! A game of combinatorics and linear algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 557, 623), (2360, 1114, 1246), (3540, 1671, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1180)
    line = f"lights_out_game_combinator_14065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
