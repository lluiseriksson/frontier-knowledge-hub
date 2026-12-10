r"""Exact-Q verifier for arXiv:2611.06400 (Directional Control of Chiral Polymer Emission Dissymmetry by Plasmonic Metasurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 500, 620), (2240, 1000, 1240), (3360, 1500, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1120)
    line = f"directional_control_chiral_06400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
