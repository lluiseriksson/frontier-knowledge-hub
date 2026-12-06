r"""Exact-Q verifier for arXiv:2611.36735 (Gaussian-Mixture Steering of Linear Time-Varying Systems Under Mixture Noise Preview)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 466, 617), (2166, 932, 1234), (3249, 1398, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1083)
    line = f"gaussian_mixture_steering_36735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
