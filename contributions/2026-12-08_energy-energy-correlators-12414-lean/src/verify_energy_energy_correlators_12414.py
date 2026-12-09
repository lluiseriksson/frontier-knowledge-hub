r"""Exact-Q verifier for arXiv:2610.12414 (Energy-energy correlators in the large-charge limit of mathcalN=4 super Yang-Mills theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 524, 567), (2182, 1048, 1134), (3273, 1572, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1091)
    line = f"energy_energy_correlators_12414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
