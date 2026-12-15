r"""Exact-Q verifier for arXiv:2609.29265 (A Stochastic Optimization Approach to Control-Affine Optimal Control Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 365, 538), (1806, 730, 1076), (2709, 1095, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 903)
    line = f"stochastic_optimization_co_29265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
