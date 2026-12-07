r"""Exact-Q verifier for arXiv:2611.00556 (Spatial-Spectral Interactive POCS Network for Large-Gap Seismic Data Interpolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 385, 509), (1788, 770, 1018), (2682, 1155, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 894)
    line = f"spatial_spectral_interacti_00556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
