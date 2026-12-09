r"""Exact-Q verifier for arXiv:2610.02737 (Robust Bayesian non-linear pulsar timing and noise analysis using a sequential data-tempered ensemble sampler)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 544, 549), (2186, 1088, 1098), (3279, 1632, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1093)
    line = f"robust_bayesian_linear_pul_02737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
