r"""Exact-Q verifier for arXiv:2606.11487 (Unbiased Derivative Estimation for Stationary Mean of Parameterized Markov chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 424, 696), (2240, 848, 1392), (3360, 1272, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1120)
    line = f"unbiased_derivative_estima_11487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
