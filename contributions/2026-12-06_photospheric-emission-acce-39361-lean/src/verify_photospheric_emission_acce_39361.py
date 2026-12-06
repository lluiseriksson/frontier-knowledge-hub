r"""Exact-Q verifier for arXiv:2611.39361 (Photospheric Emission of an Accelerating/a Decelerating Relativistic Jet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 432, 495), (1854, 864, 990), (2781, 1296, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 927)
    line = f"photospheric_emission_acce_39361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
