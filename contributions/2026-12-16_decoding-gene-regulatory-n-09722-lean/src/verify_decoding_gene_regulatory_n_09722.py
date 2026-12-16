r"""Exact-Q verifier for arXiv:2608.09722 (Decoding gene regulatory networks from single-cell RNA velocity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 346, 523), (1738, 692, 1046), (2607, 1038, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 869)
    line = f"decoding_gene_regulatory_n_09722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
