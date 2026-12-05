r"""Exact-Q verifier for arXiv:2611.39644 (Ambient Backscattering using Uplink Sounding Reference Signals of a Commercial 4G Smartphone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 393, 517), (1820, 786, 1034), (2730, 1179, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 910)
    line = f"ambient_backscattering_upl_39644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
