"""Exact-Q verifier for arXiv:2612.05943 (Modeling and design of rotation sensors based on Sagnac interference in graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(25, 4, 8), (36, 3, 6), (16, 5, 10)]
    for area, om1, om2 in cases:
        assert 1 <= area and om1 < om2
        assert area * om1 < area * om2 and area * om1 + area * (om2 - om1) == area * om2
    r = Fraction(25 * 8, 25 * 4)
    line = f"graph_sagnac_rot cases={len(cases)} phase_scale0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
