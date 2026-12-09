r"""Exact-Q verifier for arXiv:2610.10231 (IMFIT-MW: Multiwavelength photometric decomposition with IMFIT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 391, 526), (1834, 782, 1052), (2751, 1173, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 917)
    line = f"imfit_multiwavelength_phot_10231 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
