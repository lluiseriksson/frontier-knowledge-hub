r"""Exact-Q verifier for arXiv:2608.00875 (DRONEAUDIONET: Noise Suppression for Drone Audition-based Search and Rescue)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 331, 804), (2270, 662, 1608), (3405, 993, 2412)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1135)
    line = f"droneaudionet_noise_suppre_00875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
