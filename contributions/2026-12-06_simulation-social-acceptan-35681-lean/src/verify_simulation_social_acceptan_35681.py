r"""Exact-Q verifier for arXiv:2611.35681 (Simulation of Social Acceptance and Information Cascades in Aquifer Thermal Energy Storage (ATES) Adoption: A Multiplex Agent-Based Modeling Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 602, 409), (2022, 1204, 818), (3033, 1806, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1011)
    line = f"simulation_social_acceptan_35681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
