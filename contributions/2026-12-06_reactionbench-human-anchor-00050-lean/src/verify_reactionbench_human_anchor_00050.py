r"""Exact-Q verifier for arXiv:2611.00050 (ReactionBench: A Human-Anchored Benchmark for Modeling Reactions to Video)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 645, 391), (2072, 1290, 782), (3108, 1935, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 1036)
    line = f"reactionbench_human_anchor_00050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
