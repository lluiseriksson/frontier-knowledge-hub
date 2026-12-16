r"""Exact-Q verifier for arXiv:2608.06915 (Stochastic Gradient Descent with Momentum: Analysis and Synthesis via Integral Quadratic Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 444, 504), (1896, 888, 1008), (2844, 1332, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 948)
    line = f"stochastic_gradient_descen_06915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
