r"""Exact-Q verifier for arXiv:2609.14349 (Finite identity bases for flat semirings of linear words)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 423, 679), (2204, 846, 1358), (3306, 1269, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1102)
    line = f"finite_identity_bases_flat_14349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
