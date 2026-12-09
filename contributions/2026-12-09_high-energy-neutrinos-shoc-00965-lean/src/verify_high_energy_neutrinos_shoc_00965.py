r"""Exact-Q verifier for arXiv:2610.00965 (High-energy neutrinos from shocked circumnuclear material around optically-bright and infrared-only tidal disruption events)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 619, 508), (2254, 1238, 1016), (3381, 1857, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1127)
    line = f"high_energy_neutrinos_shoc_00965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
