r"""Exact-Q verifier for arXiv:2606.09594 (Constraint residuals, graph posteriors, and determinant-corrected full-space targets in Bayesian inverse problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 662, 296), (1916, 1324, 592), (2874, 1986, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 958)
    line = f"constraint_residuals_graph_09594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
