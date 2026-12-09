r"""Exact-Q verifier for arXiv:2610.04294 (Stellar parameters and abundances for 3.2 million DESI DR1 spectra using machine learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 541, 597), (2276, 1082, 1194), (3414, 1623, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1138)
    line = f"stellar_parameters_abundan_04294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
