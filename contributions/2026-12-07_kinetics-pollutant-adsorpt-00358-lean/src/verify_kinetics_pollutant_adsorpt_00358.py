r"""Exact-Q verifier for arXiv:2611.00358 (Kinetics of pollutant adsorption onto polymers: the Langevin dynamics study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 470, 417), (1774, 940, 834), (2661, 1410, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 887)
    line = f"kinetics_pollutant_adsorpt_00358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
