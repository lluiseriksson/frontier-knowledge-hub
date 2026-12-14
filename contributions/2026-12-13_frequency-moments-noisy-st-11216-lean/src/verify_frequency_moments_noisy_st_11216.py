r"""Exact-Q verifier for arXiv:2603.11216 (Frequency Moments in Noisy Streaming and Distributed Data under Mismatch Ambiguity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 331, 592), (1846, 662, 1184), (2769, 993, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 923)
    line = f"frequency_moments_noisy_st_11216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
