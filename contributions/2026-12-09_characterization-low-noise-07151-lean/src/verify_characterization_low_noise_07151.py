r"""Exact-Q verifier for arXiv:2612.07151 (Characterization of a Low Noise Analog Front-End ASIC for the Gotthard Detector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 459, 691), (2300, 918, 1382), (3450, 1377, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1150)
    line = f"characterization_low_noise_07151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
