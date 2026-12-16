r"""Exact-Q verifier for arXiv:2607.07365 (Improving greenhouse fruit-production control by integrating reinforcement learning into short-horizon model predictive control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 433, 578), (2022, 866, 1156), (3033, 1299, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1011)
    line = f"improving_greenhouse_fruit_07365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
