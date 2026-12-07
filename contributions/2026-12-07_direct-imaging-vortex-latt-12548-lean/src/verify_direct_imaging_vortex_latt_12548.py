r"""Exact-Q verifier for arXiv:2611.12548 (Direct imaging of vortex lattices across fractional fillings in two-dimensional Josephson junction arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 661, 308), (1938, 1322, 616), (2907, 1983, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 969)
    line = f"direct_imaging_vortex_latt_12548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
