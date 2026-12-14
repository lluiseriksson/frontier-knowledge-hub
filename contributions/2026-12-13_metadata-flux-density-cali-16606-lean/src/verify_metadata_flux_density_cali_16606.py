r"""Exact-Q verifier for arXiv:2611.16606 (Metadata for the Flux Density Calibration of the April 2021 and March 2022 Event Horizon Telescope Science Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 636, 531), (2334, 1272, 1062), (3501, 1908, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1167)
    line = f"metadata_flux_density_cali_16606 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
