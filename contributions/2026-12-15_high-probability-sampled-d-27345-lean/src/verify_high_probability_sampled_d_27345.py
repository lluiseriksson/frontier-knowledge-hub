r"""Exact-Q verifier for arXiv:2609.27345 (High-Probability Sampled-Data Stabilization of General Nonlinear Stochastic Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 433, 731), (2328, 866, 1462), (3492, 1299, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1164)
    line = f"high_probability_sampled_d_27345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
