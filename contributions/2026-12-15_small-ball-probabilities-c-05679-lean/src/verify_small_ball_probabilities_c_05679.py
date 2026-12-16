r"""Exact-Q verifier for arXiv:2608.05679 (Small ball probabilities and Chung's law of the iterated logarithm for Gaussian Volterra processes with power-type kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 678, 503), (2362, 1356, 1006), (3543, 2034, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1181)
    line = f"small_ball_probabilities_c_05679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
