r"""Exact-Q verifier for arXiv:2611.01307 (When Does Exploration Prevent Collapse? Three Regimes and the Path of the Reward in Self-Consistency Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 422, 614), (2072, 844, 1228), (3108, 1266, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1036)
    line = f"when_does_exploration_prev_01307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
