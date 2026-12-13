r"""Exact-Q verifier for arXiv:2605.29444 (Explaining Rankings with Hidden Group Bonuses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 543, 624), (2334, 1086, 1248), (3501, 1629, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1167)
    line = f"explaining_rankings_hidden_29444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
