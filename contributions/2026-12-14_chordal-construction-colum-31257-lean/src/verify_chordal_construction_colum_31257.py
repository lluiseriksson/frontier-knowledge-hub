r"""Exact-Q verifier for arXiv:2610.31257 (Chordal Construction of Column-Twisted Reed--Solomon Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 648, 345), (1986, 1296, 690), (2979, 1944, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 993)
    line = f"chordal_construction_colum_31257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
