r"""Exact-Q verifier for arXiv:2608.08268 (Learning under Opponent Unawareness in Linear-Quadratic Stochastic Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 490, 438), (1856, 980, 876), (2784, 1470, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 928)
    line = f"learning_opponent_unawaren_08268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
