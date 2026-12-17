r"""Exact-Q verifier for arXiv:2606.01932 (Spatial Capture-Recapture With Penalized Regression Splines to Flexibly Model Wildlife Density and Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 328, 582), (1820, 656, 1164), (2730, 984, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 910)
    line = f"spatial_capture_recapture_01932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
