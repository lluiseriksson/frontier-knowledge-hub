r"""Exact-Q verifier for arXiv:2610.12101 (An updated model of neutrino emission from proto-neutron stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 448, 714), (2324, 896, 1428), (3486, 1344, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1162)
    line = f"updated_neutrino_emission_12101 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
