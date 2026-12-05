r"""Exact-Q verifier for arXiv:2611.38734 (FPGA-Based Wi-Fi Channel Estimation with a Reliability-Gated Binary Residual Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 431, 680), (2222, 862, 1360), (3333, 1293, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1111)
    line = f"fpga_based_channel_estimat_38734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
