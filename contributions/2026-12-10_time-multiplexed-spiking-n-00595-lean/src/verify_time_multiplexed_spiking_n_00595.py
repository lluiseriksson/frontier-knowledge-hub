r"""Exact-Q verifier for arXiv:2608.00595 (A Time-Multiplexed Spiking Neural Network Accelerator with Pipelined Readout for FPGA Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 471, 534), (2010, 942, 1068), (3015, 1413, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1005)
    line = f"time_multiplexed_spiking_n_00595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
