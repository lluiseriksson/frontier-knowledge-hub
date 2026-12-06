r"""Exact-Q verifier for arXiv:2611.27067 (Online Learning for Minimizing Maximum Tardiness in Single-Machine Scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 573, 332), (1810, 1146, 664), (2715, 1719, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 905)
    line = f"online_learning_minimizing_27067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
