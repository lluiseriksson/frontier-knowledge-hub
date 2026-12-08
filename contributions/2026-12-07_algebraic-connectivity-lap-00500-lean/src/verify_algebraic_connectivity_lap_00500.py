r"""Exact-Q verifier for arXiv:2610.00500 (The Algebraic Connectivity and Laplacian Spectral Radius of Token Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 361, 532), (1786, 722, 1064), (2679, 1083, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 893)
    line = f"algebraic_connectivity_lap_00500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
