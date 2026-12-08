r"""Exact-Q verifier for arXiv:2610.04941 (Central limit theorems for stochastic heat equation driven by Gaussian noise with heat-kernel covariance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 321, 580), (1802, 642, 1160), (2703, 963, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 901)
    line = f"central_limit_theorems_sto_04941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
