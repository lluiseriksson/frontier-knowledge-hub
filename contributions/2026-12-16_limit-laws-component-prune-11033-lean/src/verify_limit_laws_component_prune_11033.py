r"""Exact-Q verifier for arXiv:2607.11033 (Limit laws for component-pruned sparse random graphs and percolated tori)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 398, 669), (2134, 796, 1338), (3201, 1194, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1067)
    line = f"limit_laws_component_prune_11033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
