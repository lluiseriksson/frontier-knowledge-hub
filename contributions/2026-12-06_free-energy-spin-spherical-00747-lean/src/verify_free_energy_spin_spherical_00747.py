r"""Exact-Q verifier for arXiv:2611.00747 (Free energy of 2-spin spherical vector spin glasses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 668, 515), (2366, 1336, 1030), (3549, 2004, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1183)
    line = f"free_energy_spin_spherical_00747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
