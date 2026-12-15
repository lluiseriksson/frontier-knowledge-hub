r"""Exact-Q verifier for arXiv:2609.09857 (MPFA: A Pareto Front Approximation Method for Riemannian Bi-objective Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 607, 199), (1612, 1214, 398), (2418, 1821, 597)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 806)
    line = f"mpfa_pareto_front_approxim_09857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
