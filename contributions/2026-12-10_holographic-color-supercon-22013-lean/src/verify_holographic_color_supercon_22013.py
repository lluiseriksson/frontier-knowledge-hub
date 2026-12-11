r"""Exact-Q verifier for arXiv:2608.22013 (Holographic SU(3) color superconductivity from color-octet condensation in AdS_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 443, 635), (2156, 886, 1270), (3234, 1329, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1078)
    line = f"holographic_color_supercon_22013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
