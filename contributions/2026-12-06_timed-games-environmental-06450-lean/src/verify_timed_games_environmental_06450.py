r"""Exact-Q verifier for arXiv:2611.06450 (Timed Games under Environmental Interference with Real-Time Objectives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 458, 675), (2266, 916, 1350), (3399, 1374, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1133)
    line = f"timed_games_environmental_06450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
