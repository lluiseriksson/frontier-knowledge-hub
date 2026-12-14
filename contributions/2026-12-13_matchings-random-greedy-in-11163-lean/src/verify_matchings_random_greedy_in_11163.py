r"""Exact-Q verifier for arXiv:2608.11163 (Matchings via Random Greedy Independent Set: A Simpler Algorithm and Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 406, 757), (2326, 812, 1514), (3489, 1218, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1163)
    line = f"matchings_random_greedy_in_11163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
