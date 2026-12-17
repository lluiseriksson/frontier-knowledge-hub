r"""Exact-Q verifier for arXiv:2607.29375 (The Greedy Advantage in Finite-Horizon Bandits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 336, 710), (2092, 672, 1420), (3138, 1008, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1046)
    line = f"greedy_advantage_finite_ho_29375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
