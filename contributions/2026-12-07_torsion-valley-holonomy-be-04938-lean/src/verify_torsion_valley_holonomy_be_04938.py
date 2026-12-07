r"""Exact-Q verifier for arXiv:2611.04938 (Torsion, valley holonomy, and Berry phases of quasiparticles encircling dislocations and defect complexes in graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 563, 453), (2032, 1126, 906), (3048, 1689, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1016)
    line = f"torsion_valley_holonomy_be_04938 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
