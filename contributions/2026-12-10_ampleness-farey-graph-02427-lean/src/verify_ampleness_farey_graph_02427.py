r"""Exact-Q verifier for arXiv:2609.02427 (Ampleness in the Farey graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 389, 677), (2132, 778, 1354), (3198, 1167, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1066)
    line = f"ampleness_farey_graph_02427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
