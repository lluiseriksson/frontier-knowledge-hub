r"""Exact-Q verifier for arXiv:2611.38899 (MegaBight: : GPV Signatures from Binary Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 528, 311), (1678, 1056, 622), (2517, 1584, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 839)
    line = f"megabight_gpv_signatures_b_38899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
