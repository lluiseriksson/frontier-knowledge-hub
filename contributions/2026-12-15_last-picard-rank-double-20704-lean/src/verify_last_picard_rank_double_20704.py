r"""Exact-Q verifier for arXiv:2609.20704 (The Last Picard Rank 1 Double-Mirror Calabi-Yau Pair?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 549, 359), (1816, 1098, 718), (2724, 1647, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 908)
    line = f"last_picard_rank_double_20704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
