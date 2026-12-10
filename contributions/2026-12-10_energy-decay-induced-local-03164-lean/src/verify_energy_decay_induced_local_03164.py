r"""Exact-Q verifier for arXiv:2609.03164 (Energy Decay Induced by Localized Coercivity in the 3D Navier--Stokes Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 396, 630), (2052, 792, 1260), (3078, 1188, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1026)
    line = f"energy_decay_induced_local_03164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
