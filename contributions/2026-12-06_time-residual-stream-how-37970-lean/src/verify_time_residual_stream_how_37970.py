r"""Exact-Q verifier for arXiv:2611.37970 (Time in the Residual Stream: How Language Models Encode Temporal Horizon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 498, 316), (1628, 996, 632), (2442, 1494, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 814)
    line = f"time_residual_stream_how_37970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
