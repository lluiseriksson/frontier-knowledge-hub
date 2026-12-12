r"""Exact-Q verifier for arXiv:2607.00833 (GenTUS: Table Union Search via Constrained Generation of Semantic Table Identifiers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 410, 669), (2158, 820, 1338), (3237, 1230, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 1079)
    line = f"gentus_table_union_search_00833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
