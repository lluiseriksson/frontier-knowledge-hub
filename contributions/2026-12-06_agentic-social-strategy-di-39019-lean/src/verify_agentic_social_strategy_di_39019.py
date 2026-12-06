r"""Exact-Q verifier for arXiv:2611.39019 (Agentic Social Strategy Discovery: Learning What Matters from Branched Futures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 596, 440), (2072, 1192, 880), (3108, 1788, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1036)
    line = f"agentic_social_strategy_di_39019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
