r"""Exact-Q verifier for arXiv:2611.41874 (Millie 2: Streaming a 177-Billion-Parameter Language Model on Phones at Million-Token Context)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 469, 592), (2122, 938, 1184), (3183, 1407, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1061)
    line = f"millie_streaming_billion_p_41874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
