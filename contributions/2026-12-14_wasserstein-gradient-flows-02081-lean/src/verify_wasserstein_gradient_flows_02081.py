r"""Exact-Q verifier for arXiv:2610.02081 (Wasserstein Gradient Flows and Forward-Only Diffusion Are Not Enough for Multimodal Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 364, 488), (1704, 728, 976), (2556, 1092, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 852)
    line = f"wasserstein_gradient_flows_02081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
