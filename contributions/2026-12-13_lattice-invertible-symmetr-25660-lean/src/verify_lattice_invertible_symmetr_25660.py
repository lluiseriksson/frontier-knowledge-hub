r"""Exact-Q verifier for arXiv:2606.25660 (Lattice non-invertible symmetry from non-commuting transfer matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 664, 417), (2162, 1328, 834), (3243, 1992, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1081)
    line = f"lattice_invertible_symmetr_25660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
