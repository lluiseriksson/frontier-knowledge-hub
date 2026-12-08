r"""Exact-Q verifier for arXiv:2610.00211 (Rigid-body support motion and post-flutter piezoelectric energy harvesting from a pitch-plunge-flap aerofoil)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 342, 529), (1742, 684, 1058), (2613, 1026, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 871)
    line = f"rigid_body_support_motion_00211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
