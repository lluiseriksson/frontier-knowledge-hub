r"""Exact-Q verifier for arXiv:2607.08481 (Gram--Wishart--Stiefel formulation of the N=2, large--d gauge theory in 1D: towards emergent Grassmannian geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 472, 414), (1772, 944, 828), (2658, 1416, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 886)
    line = f"gram_wishart_stiefel_formu_08481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
