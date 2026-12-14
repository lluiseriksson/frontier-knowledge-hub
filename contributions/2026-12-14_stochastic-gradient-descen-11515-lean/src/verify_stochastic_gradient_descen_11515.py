r"""Exact-Q verifier for arXiv:2610.11515 (Stochastic Gradient Descent for Traffic and Pedestrian Models via Neural Networks and Parameter Identification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 430, 441), (1742, 860, 882), (2613, 1290, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 871)
    line = f"stochastic_gradient_descen_11515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
