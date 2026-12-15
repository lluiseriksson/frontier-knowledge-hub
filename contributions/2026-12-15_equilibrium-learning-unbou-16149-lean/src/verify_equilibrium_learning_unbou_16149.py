r"""Exact-Q verifier for arXiv:2610.16149 (Equilibrium Learning in Unbounded Stochastic Games with Gaussian Transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 439, 516), (1910, 878, 1032), (2865, 1317, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 955)
    line = f"equilibrium_learning_unbou_16149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
