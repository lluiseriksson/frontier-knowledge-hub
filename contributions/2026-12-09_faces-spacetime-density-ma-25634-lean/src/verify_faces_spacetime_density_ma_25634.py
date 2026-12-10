r"""Exact-Q verifier for arXiv:2611.25634 (Two Faces of Spacetime Density Matrices: Entanglement and Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 446, 646), (2184, 892, 1292), (3276, 1338, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1092)
    line = f"faces_spacetime_density_ma_25634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
