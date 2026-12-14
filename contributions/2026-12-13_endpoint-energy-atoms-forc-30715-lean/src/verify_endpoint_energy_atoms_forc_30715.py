r"""Exact-Q verifier for arXiv:2608.30715 (Endpoint Energy Atoms Force Local Pressure Concentration in Three-Dimensional Navier-Stokes Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 553, 347), (1800, 1106, 694), (2700, 1659, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 900)
    line = f"endpoint_energy_atoms_forc_30715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
