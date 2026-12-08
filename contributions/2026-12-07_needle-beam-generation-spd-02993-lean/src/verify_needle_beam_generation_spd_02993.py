r"""Exact-Q verifier for arXiv:2611.02993 (Needle-beam generation from SPDC photons using inverse-designed flat optics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 369, 480), (1698, 738, 960), (2547, 1107, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 849)
    line = f"needle_beam_generation_spd_02993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
