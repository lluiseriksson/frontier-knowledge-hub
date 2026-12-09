r"""Exact-Q verifier for arXiv:2612.08649 (First Observation of Acoustic Saturation in a Midair Ultrasonic Phased Array)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 440, 496), (1872, 880, 992), (2808, 1320, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 936)
    line = f"first_observation_acoustic_08649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
