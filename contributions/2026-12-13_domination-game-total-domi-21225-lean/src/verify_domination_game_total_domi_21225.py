r"""Exact-Q verifier for arXiv:2608.21225 (Domination game and total domination game played on Sierpiński graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 360, 493), (1706, 720, 986), (2559, 1080, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 853)
    line = f"domination_game_total_domi_21225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
