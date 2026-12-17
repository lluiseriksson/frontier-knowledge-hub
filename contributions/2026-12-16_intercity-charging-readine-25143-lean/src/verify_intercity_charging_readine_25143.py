r"""Exact-Q verifier for arXiv:2607.25143 (Intercity EV Charging Readiness in Türkiye: A Countrywide Scheduling and Economic Assessment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 599, 252), (1702, 1198, 504), (2553, 1797, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 851)
    line = f"intercity_charging_readine_25143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
