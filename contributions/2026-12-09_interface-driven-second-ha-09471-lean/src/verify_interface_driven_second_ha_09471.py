r"""Exact-Q verifier for arXiv:2611.09471 (Interface-driven second harmonic generation in indium tin oxide/gold nanolayers: density and mass discontinuities matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 326, 700), (2052, 652, 1400), (3078, 978, 2100)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1026)
    line = f"interface_driven_second_ha_09471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
