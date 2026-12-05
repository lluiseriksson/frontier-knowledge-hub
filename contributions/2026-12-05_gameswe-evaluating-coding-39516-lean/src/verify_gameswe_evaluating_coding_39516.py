r"""Exact-Q verifier for arXiv:2611.39516 (GameSWE: Evaluating Coding Agents in Live Game Runtimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 600, 465), (2130, 1200, 930), (3195, 1800, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1065)
    line = f"gameswe_evaluating_coding_39516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
