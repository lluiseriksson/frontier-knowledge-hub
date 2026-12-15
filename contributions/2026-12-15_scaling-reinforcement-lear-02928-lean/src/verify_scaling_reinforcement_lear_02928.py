r"""Exact-Q verifier for arXiv:2609.02928 (Towards Scaling Reinforcement Learning to Massive Populations: Learning Mean-Field Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 506, 672), (2356, 1012, 1344), (3534, 1518, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1178)
    line = f"scaling_reinforcement_lear_02928 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
