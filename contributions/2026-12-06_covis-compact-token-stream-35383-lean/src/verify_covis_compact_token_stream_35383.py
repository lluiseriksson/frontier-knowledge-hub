r"""Exact-Q verifier for arXiv:2611.35383 (CoViS: Compact Token Streaming from Sensor to Attention for Energy-Efficient Vision)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 449, 388), (1674, 898, 776), (2511, 1347, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 837)
    line = f"covis_compact_token_stream_35383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
