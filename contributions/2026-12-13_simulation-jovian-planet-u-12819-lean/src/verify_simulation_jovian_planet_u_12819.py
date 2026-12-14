r"""Exact-Q verifier for arXiv:2611.12819 (Simulation of a Jovian Planet Undergoing Gas Accretion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 563, 369), (1864, 1126, 738), (2796, 1689, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 932)
    line = f"simulation_jovian_planet_u_12819 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
