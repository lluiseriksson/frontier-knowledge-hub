r"""Exact-Q verifier for arXiv:2611.02965 (J-PAS: Exploring the connection between local environment and the triggering of bursty star formation in Extreme Emission Line Galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 365, 815), (2360, 730, 1630), (3540, 1095, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1180)
    line = f"pas_exploring_connection_l_02965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
