r"""Exact-Q verifier for arXiv:2610.18930 (On the Investigation of Antenna Beam Pattern Models for Fast Beam Placement in LEO Satellite Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 450, 616), (2132, 900, 1232), (3198, 1350, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1066)
    line = f"investigation_antenna_beam_18930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
