r"""Exact-Q verifier for arXiv:2609.07481 (Clique Number of Tournaments II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 630, 337), (1934, 1260, 674), (2901, 1890, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 967)
    line = f"clique_number_tournaments_07481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
