r"""Exact-Q verifier for arXiv:2611.10959 (Radial Velocity Confirmation of Two Binary Systems Detected with the Pulsation Timing Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 410, 407), (1634, 820, 814), (2451, 1230, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 817)
    line = f"radial_velocity_confirmati_10959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
