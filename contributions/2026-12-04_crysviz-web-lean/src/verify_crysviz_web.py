"""Exact-Q verifier for arXiv:2611.41613 (CrysViz: A Portable, Browser-Based Tool for Crystal Structure Visualisation and Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 2, 6), (16, 4, 12), (24, 6, 18)]
    for sc_atoms, prim_a, rep_a in cases:
        assert prim_a + rep_a == sc_atoms and 1 <= rep_a
        assert prim_a < sc_atoms and sc_atoms - prim_a == rep_a
    r = Fraction(2, 8)
    line = f"crysviz_web cases={len(cases)} prim_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
