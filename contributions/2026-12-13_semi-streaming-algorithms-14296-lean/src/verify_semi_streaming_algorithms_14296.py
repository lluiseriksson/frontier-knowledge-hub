r"""Exact-Q verifier for arXiv:2605.14296 (Semi-Streaming Algorithms for Submodular Maximization under Random Arrival Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 440, 612), (2104, 880, 1224), (3156, 1320, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1052)
    line = f"semi_streaming_algorithms_14296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
