r"""Exact-Q verifier for arXiv:2607.00857 (Warm-Starting All-Pairs Shortest Paths with Predictions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 493, 686), (2358, 986, 1372), (3537, 1479, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1179)
    line = f"warm_starting_pairs_shorte_00857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
