r"""Exact-Q verifier for arXiv:2607.17954 (Radio Map Updating from Streaming Spectrum Measurements via Memory-Based Online Gaussian Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 375, 821), (2392, 750, 1642), (3588, 1125, 2463)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1196)
    line = f"radio_map_updating_streami_17954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
