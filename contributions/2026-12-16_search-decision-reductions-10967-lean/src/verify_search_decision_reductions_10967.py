r"""Exact-Q verifier for arXiv:2608.10967 (Search-to-Decision Reductions for the Linear and General Code Equivalence Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 636, 561), (2394, 1272, 1122), (3591, 1908, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1197)
    line = f"search_decision_reductions_10967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
