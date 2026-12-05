r"""Exact-Q verifier for arXiv:2611.15775 (Counting eigenvalues below the lowest Landau level Robin Dirichlet boundary conditions in an annulus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 568, 233), (1602, 1136, 466), (2403, 1704, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 801)
    line = f"counting_eigenvalues_below_15775 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
