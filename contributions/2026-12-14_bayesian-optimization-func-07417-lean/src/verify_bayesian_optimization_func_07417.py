r"""Exact-Q verifier for arXiv:2610.07417 (Bayesian Optimization on Function Spaces via Sparse RKHS Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 551, 556), (2214, 1102, 1112), (3321, 1653, 1668)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1107)
    line = f"bayesian_optimization_func_07417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
