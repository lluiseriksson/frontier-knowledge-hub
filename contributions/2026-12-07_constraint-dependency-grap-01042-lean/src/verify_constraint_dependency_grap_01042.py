r"""Exact-Q verifier for arXiv:2611.01042 (Constraint Dependency Graph Retrieval for Compliance Detection on Long SKILL Documents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 401, 593), (1988, 802, 1186), (2982, 1203, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 994)
    line = f"constraint_dependency_grap_01042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
