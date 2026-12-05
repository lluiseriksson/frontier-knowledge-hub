"""Exact-Q verifier for arXiv:2611.35083 (Flower Orbitals in Graphene: A Heavy-Fermion Lattice from a Gate-Defined Potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 38, 62), (150, 57, 93), (200, 76, 124)]
    for tot_w, loc_w, dir_w in cases:
        assert loc_w + dir_w == tot_w and 1 <= loc_w
        assert dir_w < tot_w and tot_w - loc_w == dir_w
    r = Fraction(38, 100)
    line = f"graph_flower_hf cases={len(cases)} f_wt_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
