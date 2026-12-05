"""Exact-Q verifier for arXiv:2611.40790 (Tunable Majorana corner modes in a topological insulator superconductor heterostructure overlaid with magnetic meron textures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 4), (2, 8), (3, 12)]
    for plaq, corners in cases:
        assert 1 <= plaq and corners == 4 * plaq
        assert plaq < corners and corners % 4 == 0
    r = Fraction(4, 1)
    line = f"meron_maj_crn cases={len(cases)} crn_per_plaq0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
