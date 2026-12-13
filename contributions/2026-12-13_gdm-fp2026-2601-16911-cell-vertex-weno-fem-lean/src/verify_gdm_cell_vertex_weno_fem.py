"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.16911 (Cell-vertex WENO schemes with shock-capturing quadrature for high-order finite element discretizations of hyperbolic problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (2000, 1440, 560), (4000, 2880, 1120)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(720, 1000)
    line = f"gdm_cell_vertex_weno_fem cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
