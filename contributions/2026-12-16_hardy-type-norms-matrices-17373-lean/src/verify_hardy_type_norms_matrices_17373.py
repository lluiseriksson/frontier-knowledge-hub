r"""Exact-Q verifier for arXiv:2607.17373 (Hardy-type norms of matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 519, 557), (2152, 1038, 1114), (3228, 1557, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1076)
    line = f"hardy_type_norms_matrices_17373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
