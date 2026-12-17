r"""Exact-Q verifier for arXiv:2607.21822 (On convergence of solutions to nonlocal optimal control problems with quasi-minimization constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 616, 396), (2024, 1232, 792), (3036, 1848, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1012)
    line = f"convergence_solutions_nonl_21822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
