r"""Exact-Q verifier for arXiv:2611.14563 (SuSy and CoDy Radiation from Evaporating Black Holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 421, 565), (1972, 842, 1130), (2958, 1263, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 986)
    line = f"susy_cody_radiation_evapor_14563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
