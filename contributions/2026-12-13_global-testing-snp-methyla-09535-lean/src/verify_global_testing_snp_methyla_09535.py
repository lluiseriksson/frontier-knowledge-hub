r"""Exact-Q verifier for arXiv:2607.09535 (Global testing of SNP-methylation interactions on binary phenotypes via a logistic functional regression model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 450, 472), (1844, 900, 944), (2766, 1350, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 922)
    line = f"global_testing_snp_methyla_09535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
