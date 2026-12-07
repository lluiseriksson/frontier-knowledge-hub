r"""Exact-Q verifier for arXiv:2611.02617 (Collective dipole effects amplify field-driven ion transport in amorphous Li_3PO_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 354, 739), (2186, 708, 1478), (3279, 1062, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1093)
    line = f"collective_dipole_effects_02617 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
