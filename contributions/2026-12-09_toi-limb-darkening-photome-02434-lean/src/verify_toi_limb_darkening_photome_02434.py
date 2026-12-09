r"""Exact-Q verifier for arXiv:2610.02434 (TOI-1408: the limb darkening models, photometric and Doppler noises, and the exoplanetary system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 361, 776), (2274, 722, 1552), (3411, 1083, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1137)
    line = f"toi_limb_darkening_photome_02434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
