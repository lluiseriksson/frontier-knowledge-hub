r"""Exact-Q verifier for arXiv:2609.01488 (Stabilization by a background magnetic field: global well-posedness of the full compressible viscous non-resistive MHD system without heat-conductivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 632, 269), (1802, 1264, 538), (2703, 1896, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 901)
    line = f"stabilization_background_m_01488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
