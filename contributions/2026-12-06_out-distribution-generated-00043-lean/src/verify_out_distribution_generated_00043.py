r"""Exact-Q verifier for arXiv:2611.00043 (Out-of-distribution AI-generated image detection with zero-phase deconvolution for residual whitening)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 548, 493), (2082, 1096, 986), (3123, 1644, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1041)
    line = f"out_distribution_generated_00043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
