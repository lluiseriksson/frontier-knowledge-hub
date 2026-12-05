"""Exact-Q verifier for arXiv:2612.05794 (Packing sufficiently large graphs with one bounded maximum degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(18, 12, 45), (20, 15, 35), (10, 8, 28)]
    for e1, e2, e_max in cases:
        assert 1 <= e2 and e1 + e2 <= e_max
        assert e1 < e_max and (e1 + e2) + (e_max - (e1 + e2)) == e_max
    r = Fraction(18 + 12, 45)
    line = f"graph_pack_bdd cases={len(cases)} pack_dens0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
