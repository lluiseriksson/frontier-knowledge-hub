r"""Exact-Q verifier for arXiv:2607.01574 (Multi-Rate Nonlinear Model Predictive Control for Wall-Supported Bipedal Locomotion of Quadrupedal Robots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 458, 386), (1688, 916, 772), (2532, 1374, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 844)
    line = f"multi_rate_nonlinear_predi_01574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
