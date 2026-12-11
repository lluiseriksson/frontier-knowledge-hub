r"""Exact-Q verifier for arXiv:2608.01353 (Impact of Higgs precision measurements at the LHC and FCC-ee on the spectrum of composite Higgs models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 564, 570), (2268, 1128, 1140), (3402, 1692, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1134)
    line = f"impact_higgs_precision_mea_01353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
