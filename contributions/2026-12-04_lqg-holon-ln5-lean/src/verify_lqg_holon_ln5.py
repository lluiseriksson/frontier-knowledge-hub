"""Exact-Q verifier for arXiv:2611.39722 (Lecture Notes in Loop Quantum Gravity LN5: Holonomies and discrete connections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 15, 10), (36, 22, 15), (48, 29, 20)]
    for edges_e, verts_v, loops_l in cases:
        assert edges_e - verts_v + 1 == loops_l and 1 <= loops_l
        assert verts_v - 1 < edges_e and edges_e - (verts_v - 1) == loops_l
    r = Fraction(10, 24)
    line = f"lqg_holon_ln5 cases={len(cases)} ind_cyc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
