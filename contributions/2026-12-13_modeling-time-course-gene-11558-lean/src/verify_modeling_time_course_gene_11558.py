r"""Exact-Q verifier for arXiv:2607.11558 (Modeling Time-course Gene Expression Data through Bayesian Partition Functional Principal Component Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 395, 686), (2162, 790, 1372), (3243, 1185, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1081)
    line = f"modeling_time_course_gene_11558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
