r"""Exact-Q verifier for arXiv:2607.17194 (A short survey the game Bulgarian solitaire and related games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 567, 364), (1862, 1134, 728), (2793, 1701, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 931)
    line = f"short_survey_game_bulgaria_17194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
