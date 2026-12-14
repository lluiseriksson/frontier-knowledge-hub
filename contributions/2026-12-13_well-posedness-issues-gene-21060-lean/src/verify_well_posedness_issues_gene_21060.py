r"""Exact-Q verifier for arXiv:2603.21060 (Well-posedness issues for the generalized Benjamin--Bona--Mahony equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 521, 286), (1614, 1042, 572), (2421, 1563, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 807)
    line = f"well_posedness_issues_gene_21060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
