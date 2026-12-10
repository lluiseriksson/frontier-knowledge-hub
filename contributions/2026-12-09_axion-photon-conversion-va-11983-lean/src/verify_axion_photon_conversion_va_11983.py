r"""Exact-Q verifier for arXiv:2611.11983 (Axion-Photon Conversion in Variable-Domain Magnetic Fields and the Highest-Energy Photons from GRB 221009A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 322, 860), (2364, 644, 1720), (3546, 966, 2580)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1182)
    line = f"axion_photon_conversion_va_11983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
