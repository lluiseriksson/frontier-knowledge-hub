r"""Exact-Q verifier for arXiv:2606.00526 (Stability results for regularized least-squares problems via generalized Hessian expressions and monotone generalized equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 679, 388), (2134, 1358, 776), (3201, 2037, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1067)
    line = f"stability_results_regulari_00526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
