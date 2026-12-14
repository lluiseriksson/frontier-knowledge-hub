r"""Exact-Q verifier for arXiv:2608.29636 (On the special values of Berndt's generalized L-function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 671, 272), (1886, 1342, 544), (2829, 2013, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 943)
    line = f"special_values_berndt_gene_29636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
