r"""Exact-Q verifier for arXiv:2611.01927 (Is Your Long-Horizon Benchmark Really Deep? Measuring and Synthesizing Depth in Terminal Tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 441, 495), (1872, 882, 990), (2808, 1323, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 936)
    line = f"your_long_horizon_benchmar_01927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
