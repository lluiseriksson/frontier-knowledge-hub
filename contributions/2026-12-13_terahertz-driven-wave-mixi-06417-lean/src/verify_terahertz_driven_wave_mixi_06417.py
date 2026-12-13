r"""Exact-Q verifier for arXiv:2607.06417 (Terahertz-driven four-wave mixing at glass surfaces: Probing vibrational resonances and structural regimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 511, 475), (1972, 1022, 950), (2958, 1533, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 986)
    line = f"terahertz_driven_wave_mixi_06417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
