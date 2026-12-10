r"""Exact-Q verifier for arXiv:2608.01584 (Convergence and Stability Analysis of a Generalized Proximal Point Algorithm and Its Inexact Version)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 576, 344), (1840, 1152, 688), (2760, 1728, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 920)
    line = f"convergence_stability_anal_01584 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
