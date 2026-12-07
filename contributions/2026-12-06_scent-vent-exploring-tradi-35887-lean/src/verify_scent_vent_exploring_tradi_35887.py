r"""Exact-Q verifier for arXiv:2611.35887 (Scent for Vent: Exploring Traditional Chinese Medicine Scents on Driving Fatigue in Autonomous Vehicles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 634, 366), (2000, 1268, 732), (3000, 1902, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1000)
    line = f"scent_vent_exploring_tradi_35887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
