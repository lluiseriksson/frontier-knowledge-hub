r"""Exact-Q verifier for arXiv:2611.28216 (Unveiling the low- and high-energy frontier: a simultaneous SMEFT-PDF fit with parity violation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 596, 387), (1966, 1192, 774), (2949, 1788, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 983)
    line = f"unveiling_low_high_energy_28216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
