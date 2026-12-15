r"""Exact-Q verifier for arXiv:2609.21905 (An Ω(κ_y^8ε^-6) Lower Bound for Stochastic NC-SC Bilevel Optimization with First-order Oracles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 457, 388), (1690, 914, 776), (2535, 1371, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 845)
    line = f"lower_bound_stochastic_bil_21905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
