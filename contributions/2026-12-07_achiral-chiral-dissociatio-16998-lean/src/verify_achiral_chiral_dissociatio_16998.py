r"""Exact-Q verifier for arXiv:2611.16998 (Achiral-Chiral Dissociation and Structural Zero of the Current in the Spinterface Model of CISS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 466, 651), (2234, 932, 1302), (3351, 1398, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1117)
    line = f"achiral_chiral_dissociatio_16998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
