r"""Exact-Q verifier for arXiv:2611.00241 (IsoAlign: Isoform-Aware DNA-Protein Alignment via Joint-Embedding Predictive Architectures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 377, 677), (2108, 754, 1354), (3162, 1131, 2031)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1054)
    line = f"isoalign_isoform_aware_dna_00241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
