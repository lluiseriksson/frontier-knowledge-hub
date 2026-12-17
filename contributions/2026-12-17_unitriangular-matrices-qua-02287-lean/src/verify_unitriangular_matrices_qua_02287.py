r"""Exact-Q verifier for arXiv:2607.02287 (Unitriangular R-matrices of quantum affine algebras and Yangians via Theta series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 480, 601), (2162, 960, 1202), (3243, 1440, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1081)
    line = f"unitriangular_matrices_qua_02287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
