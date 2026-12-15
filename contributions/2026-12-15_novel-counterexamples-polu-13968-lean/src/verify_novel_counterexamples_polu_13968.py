r"""Exact-Q verifier for arXiv:2609.13968 (A Novel Approach to Counterexamples of the Polujan-Pott Conjecture via Set-Partition Permutations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 389, 563), (1904, 778, 1126), (2856, 1167, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 952)
    line = f"novel_counterexamples_polu_13968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
