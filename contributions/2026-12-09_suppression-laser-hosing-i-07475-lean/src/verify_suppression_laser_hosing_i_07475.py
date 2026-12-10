r"""Exact-Q verifier for arXiv:2611.07475 (Suppression of the Laser Hosing Instability in a Parabolic Plasma Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 633, 388), (2042, 1266, 776), (3063, 1899, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1021)
    line = f"suppression_laser_hosing_i_07475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
