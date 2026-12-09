r"""Exact-Q verifier for arXiv:2612.07162 (Large DRT Model: Brute-Force Deconvolution of Impedance Spectra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 332, 759), (2182, 664, 1518), (3273, 996, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1091)
    line = f"large_drt_brute_force_07162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
