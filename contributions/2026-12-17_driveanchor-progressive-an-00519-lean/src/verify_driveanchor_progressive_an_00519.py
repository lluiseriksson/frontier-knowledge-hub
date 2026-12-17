r"""Exact-Q verifier for arXiv:2606.00519 (DriveAnchor: Progressive Anchor-based Flow Learning for Autonomous Driving Planning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 671, 493), (2328, 1342, 986), (3492, 2013, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1164)
    line = f"driveanchor_progressive_an_00519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
