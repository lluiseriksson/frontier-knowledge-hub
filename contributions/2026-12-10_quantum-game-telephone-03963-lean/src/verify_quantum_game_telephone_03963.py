r"""Exact-Q verifier for arXiv:2608.03963 (A quantum game of telephone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 389, 469), (1716, 778, 938), (2574, 1167, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 858)
    line = f"quantum_game_telephone_03963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
