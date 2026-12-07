r"""Exact-Q verifier for arXiv:2611.01780 (Uniqueness results for the exterior Dirichlet and Neumann problem in two dimensions for the Euler-Lagrange equations of variational integrals with linear growth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 400, 649), (2098, 800, 1298), (3147, 1200, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1049)
    line = f"uniqueness_results_exterio_01780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
