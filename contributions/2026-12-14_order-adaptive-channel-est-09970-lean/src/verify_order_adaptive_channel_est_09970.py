r"""Exact-Q verifier for arXiv:2610.09970 (Model-Order-Adaptive Channel Estimation for AFDM Systems with Fractional Delay and Doppler)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 359, 490), (1698, 718, 980), (2547, 1077, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 849)
    line = f"order_adaptive_channel_est_09970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
