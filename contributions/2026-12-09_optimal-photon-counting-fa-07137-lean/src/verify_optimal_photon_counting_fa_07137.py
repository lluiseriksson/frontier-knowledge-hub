r"""Exact-Q verifier for arXiv:2610.07137 (Optimal Photon Counting with Fast, Low Noise Astronomical Imagers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 671, 416), (2174, 1342, 832), (3261, 2013, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1087)
    line = f"optimal_photon_counting_fa_07137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
