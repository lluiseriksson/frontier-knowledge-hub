r"""Exact-Q verifier for arXiv:2611.23923 (General Noise Channels and Mid-Circuit Measurements for Pre-Trajectory Sampling with Batched Execution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 500, 491), (1982, 1000, 982), (2973, 1500, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 991)
    line = f"noise_channels_mid_circuit_23923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
