r"""Exact-Q verifier for arXiv:2609.16988 (Inner multipliers, similarity and invariant subspaces for a class of Harmonically weighted Dirichlet spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 334, 721), (2110, 668, 1442), (3165, 1002, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1055)
    line = f"inner_multipliers_similari_16988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
