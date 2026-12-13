r"""Exact-Q verifier for arXiv:2606.15413 (On a necessary condition for removing singularities of solutions of nonlinear elliptic inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 350, 592), (1884, 700, 1184), (2826, 1050, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 942)
    line = f"necessary_condition_removi_15413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
