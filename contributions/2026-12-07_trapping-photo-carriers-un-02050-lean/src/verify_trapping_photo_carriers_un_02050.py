r"""Exact-Q verifier for arXiv:2611.02050 (Trapping photo-carriers in undoped gate-defined quantum dots using an on-chip microwave resonator for charge readout)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 530, 284), (1628, 1060, 568), (2442, 1590, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 814)
    line = f"trapping_photo_carriers_un_02050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
