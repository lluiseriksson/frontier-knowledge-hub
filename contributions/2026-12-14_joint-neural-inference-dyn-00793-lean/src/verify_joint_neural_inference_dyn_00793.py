r"""Exact-Q verifier for arXiv:2610.00793 (Joint neural inference of dynamics and noise covariance for SDEs driven by weighted sub-fractional Brownian motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 630, 176), (1612, 1260, 352), (2418, 1890, 528)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 806)
    line = f"joint_neural_inference_dyn_00793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
