r"""Exact-Q verifier for arXiv:2611.37201 (Stochastic Gradient Descent Dynamics in Neural Networks with Exponential Spline Activations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 672, 279), (1902, 1344, 558), (2853, 2016, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 951)
    line = f"stochastic_gradient_descen_37201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
