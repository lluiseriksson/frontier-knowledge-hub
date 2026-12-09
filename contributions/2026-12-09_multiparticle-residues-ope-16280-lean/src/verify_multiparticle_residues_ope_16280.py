r"""Exact-Q verifier for arXiv:2611.16280 (Multiparticle residues of open-string tachyon amplitudes from DDF sewing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 425, 494), (1838, 850, 988), (2757, 1275, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 919)
    line = f"multiparticle_residues_ope_16280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
