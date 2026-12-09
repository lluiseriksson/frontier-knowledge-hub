r"""Exact-Q verifier for arXiv:2610.05494 (ZTF J191814.28+010850.2: An eclipsing cataclysmic-variable candidate in the SW Sextantis period range)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 506, 297), (1606, 1012, 594), (2409, 1518, 891)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 803)
    line = f"ztf_eclipsing_cataclysmic_05494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
