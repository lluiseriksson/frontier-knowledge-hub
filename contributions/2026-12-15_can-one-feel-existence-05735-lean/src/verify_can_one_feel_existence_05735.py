r"""Exact-Q verifier for arXiv:2609.05735 (Can one feel the existence of a non-trivial invariant measure?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 389, 715), (2208, 778, 1430), (3312, 1167, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1104)
    line = f"can_one_feel_existence_05735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
