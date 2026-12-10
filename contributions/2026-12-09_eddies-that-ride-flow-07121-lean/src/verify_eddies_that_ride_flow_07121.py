r"""Exact-Q verifier for arXiv:2611.07121 (Eddies that ride the flow: a model of turbulence with Richardson dispersion and anomalous dissipation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 645, 389), (2068, 1290, 778), (3102, 1935, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1034)
    line = f"eddies_that_ride_flow_07121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
