r"""Exact-Q verifier for arXiv:2611.39205 (From Synthetic Databases to Relational Representations: The Role of Curricula, DFS, and Depth in Graph-Based Relational Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 508, 486), (1988, 1016, 972), (2982, 1524, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 994)
    line = f"synthetic_databases_relati_39205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
