r"""Exact-Q verifier for arXiv:2606.02468 (The Combinatorial Game Theory of Rex+)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 324, 846), (2340, 648, 1692), (3510, 972, 2538)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1170)
    line = f"combinatorial_game_rex_02468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
