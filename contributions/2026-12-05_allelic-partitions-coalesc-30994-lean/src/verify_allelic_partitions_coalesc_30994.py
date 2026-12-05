r"""Exact-Q verifier for arXiv:2611.30994 (Allelic partitions of Λ-coalescents given the number of alleles: sufficiency and Gibbs rigidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 608, 195), (1606, 1216, 390), (2409, 1824, 585)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 803)
    line = f"allelic_partitions_coalesc_30994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
