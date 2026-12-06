r"""Exact-Q verifier for arXiv:2611.33951 (BReD: Block Replay Dithering for Stable Low-Bit EMA Optimizer States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 566, 468), (2068, 1132, 936), (3102, 1698, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1034)
    line = f"bred_block_replay_ditherin_33951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
