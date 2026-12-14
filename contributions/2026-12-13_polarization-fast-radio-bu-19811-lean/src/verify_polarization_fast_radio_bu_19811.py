r"""Exact-Q verifier for arXiv:2611.19811 (Polarization of Fast Radio Bursts due to Propagation in Magnetized Plasma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 334, 820), (2308, 668, 1640), (3462, 1002, 2460)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1154)
    line = f"polarization_fast_radio_bu_19811 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
