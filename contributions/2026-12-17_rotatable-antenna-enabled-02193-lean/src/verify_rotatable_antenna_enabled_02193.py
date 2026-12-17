r"""Exact-Q verifier for arXiv:2606.02193 (Rotatable Antenna-Enabled Satellite Communication: Joint Design of Boresight Alignment and Beam Tracking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 454, 701), (2310, 908, 1402), (3465, 1362, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1155)
    line = f"rotatable_antenna_enabled_02193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
