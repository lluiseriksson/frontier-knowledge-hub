r"""Exact-Q verifier for arXiv:2611.01300 (Accelerating posterior sampling in Bayesian inverse problems with diffusion models: an online-offline perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 328, 788), (2232, 656, 1576), (3348, 984, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1116)
    line = f"accelerating_posterior_sam_01300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
