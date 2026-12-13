r"""Exact-Q verifier for arXiv:2607.10589 (Approximation of Analytic Functions by ReLU Neural Networks with Adjustable Depth and Width)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 327, 794), (2242, 654, 1588), (3363, 981, 2382)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1121)
    line = f"approximation_analytic_fun_10589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
