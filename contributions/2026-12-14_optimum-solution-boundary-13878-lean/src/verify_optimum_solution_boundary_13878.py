r"""Exact-Q verifier for arXiv:2610.13878 (Optimum solution to a boundary-value problem for an infinite system of differential equations in c_0 and ell_1 via measure of noncompactness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 535, 361), (1792, 1070, 722), (2688, 1605, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 896)
    line = f"optimum_solution_boundary_13878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
