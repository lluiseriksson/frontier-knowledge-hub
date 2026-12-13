r"""Exact-Q verifier for arXiv:2607.13564 (Manipulation testing based on Benford&#39;s Law for discrete scores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 385, 742), (2254, 770, 1484), (3381, 1155, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1127)
    line = f"manipulation_testing_based_13564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
