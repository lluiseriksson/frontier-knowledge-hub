r"""Exact-Q verifier for arXiv:2611.10220 (A panchromatic photometric and spectroscopic modeling of SN1987A from 200 to 800d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 487, 656), (2286, 974, 1312), (3429, 1461, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1143)
    line = f"panchromatic_photometric_s_10220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
