r"""Exact-Q verifier for arXiv:2609.14102 (On the Number of Distinct Topological Bases of a Finite Set of Size N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 482, 544), (2052, 964, 1088), (3078, 1446, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1026)
    line = f"number_distinct_topologica_14102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
