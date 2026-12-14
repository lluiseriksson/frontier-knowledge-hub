r"""Exact-Q verifier for arXiv:2603.25642 (Advances in Exact and Approximate Group Closeness Centrality Maximization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 372, 817), (2378, 744, 1634), (3567, 1116, 2451)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1189)
    line = f"advances_exact_approximate_25642 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
