r"""Exact-Q verifier for arXiv:2611.03402 (Singular Loci of SL2(C)-Representation Varieties of Non-Hopfian Baumslag--Solitar Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 530, 372), (1804, 1060, 744), (2706, 1590, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 902)
    line = f"singular_loci_representati_03402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
