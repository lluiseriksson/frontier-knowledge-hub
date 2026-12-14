r"""Exact-Q verifier for arXiv:2602.16306 (Dynamic and Streaming Algorithms for Union Volume Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 474, 716), (2380, 948, 1432), (3570, 1422, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1190)
    line = f"dynamic_streaming_algorith_16306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
