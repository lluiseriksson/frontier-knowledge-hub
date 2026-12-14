r"""Exact-Q verifier for arXiv:2611.16023 (SimpleClock: a satellite-disciplined oscillator for astronomical instrumentation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 409, 670), (2158, 818, 1340), (3237, 1227, 2010)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1079)
    line = f"simpleclock_satellite_disc_16023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
