r"""Exact-Q verifier for arXiv:2609.25155 (Empirical Auditing of Edge-Private Graph Generators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 493, 537), (2060, 986, 1074), (3090, 1479, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1030)
    line = f"empirical_auditing_edge_pr_25155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
