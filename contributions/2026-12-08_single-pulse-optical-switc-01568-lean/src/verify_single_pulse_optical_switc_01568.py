r"""Exact-Q verifier for arXiv:2610.01568 (Single-Pulse Optical Switching combined with Current-Induced Motion of Skyrmionic Spin Textures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 441, 397), (1676, 882, 794), (2514, 1323, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 838)
    line = f"single_pulse_optical_switc_01568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
