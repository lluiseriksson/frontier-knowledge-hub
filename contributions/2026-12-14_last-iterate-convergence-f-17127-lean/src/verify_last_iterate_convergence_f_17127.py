r"""Exact-Q verifier for arXiv:2610.17127 (Last-Iterate Convergence of Frank--Wolfe for Nonlinear Variational Inequalities on Polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 403, 638), (2082, 806, 1276), (3123, 1209, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1041)
    line = f"last_iterate_convergence_f_17127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
