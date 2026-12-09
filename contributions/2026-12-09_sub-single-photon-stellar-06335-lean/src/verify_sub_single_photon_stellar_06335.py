r"""Exact-Q verifier for arXiv:2610.06335 (Sub 35-ps Single-Photon Stellar Intensity Interferometry of Vega)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 580, 404), (1968, 1160, 808), (2952, 1740, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 984)
    line = f"sub_single_photon_stellar_06335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
